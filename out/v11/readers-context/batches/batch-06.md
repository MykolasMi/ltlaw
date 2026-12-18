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

## Lietuvos Respublikos viešųjų pirkimų įstatymas
Citing article, long: the part in question whole, the rest shortened:
95 straipsnis. Viešųjų pirkimų tarnybos kompetencija
1. Viešųjų pirkimų tarnyba atlieka šias funkcijas:
1) rengia ir (arba) priima šiame įstatyme nurodytus teisės aktus;
2) vykdo šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimų prevenciją, prižiūri, kaip laikomasi šių teisės aktų nuostatų, įskaitant šių teisės aktų nuost […]
2^1) vykdo teisės akto, reguliuojančio šio įstatymo 6 straipsnio 2 punkte nurodytus pirkimus, pažeidimų prevenciją, prižiūri, kaip laikomasi šio teisės akto nuostatų, įsk […]
3) pagal savo kompetenciją nagrinėja administracinių nusižengimų bylas;
4) teikia metodinę pagalbą, rengia rekomendacijas ir gaires šio įstatymo taikymo ir įgyvendinimo, taip pat pirkimų planavimo ir jų atlikimo klausimais, moko perkančiąsias […]
4^1) nustato pirkimų specialisto žinių patikrinimo turinio reikalavimus ir juos skelbia savo interneto svetainėje;
4^2) atlieka žinių patikrinimą pirkimų specialisto pažymėjimui gauti;
4^3) teikia metodinę pagalbą, neatlygintinai konsultuoja perkančiąsias organizacijas ir tiekėjus teisės akto, reguliuojančio šio įstatymo 6 straipsnio 2 punkte nurodytus  […]
5) renka, kaupia ir analizuoja informaciją apie pirkimus, sudarytas pirkimų sutartis, preliminariąsias sutartis ir pirkimo sutarčių įvykdymo rezultatus, pirkimų ginčus, n […]
6) analizuoja ir vertina pirkimų sistemą, pastebėjusi jos trūkumų, rengia ir šio įstatymo 92 straipsnio 1 dalyje nurodytai ministerijai teikia pasiūlymus, kaip ją tobulin […]
7) bendradarbiauja su Europos Komisija pirkimų teisės aktų taikymo klausimais;
8) persiunčia Europos Sąjungos leidinių biurui skelbti perkančiųjų organizacijų skelbimus ir užtikrina perkančiųjų organizacijų perduodamų kitų pranešimų ir informacijos  […]
9) Neteko galios nuo 2023-01-01
10) administruoja Centrinę viešųjų pirkimų informacinę sistemą;
11) administruoja perkančiųjų organizacijų pagal šio įstatymo 91 straipsnio 1 dalį paskelbtą informaciją apie pirkimo sutarties neįvykdžiusius ar netinkamai ją įvykdžiusi […]
12) kiekvienais metais rengia ir Lietuvos Respublikos Vyriausybei teikia šio įstatymo 23 straipsnio 2 dalyje nurodytų pirkimų ataskaitą;
13) teikia ir nuolat atnaujina Europos Komisijos informacinėje dokumentų saugykloje „e-Certis“ skelbiamą informaciją apie Lietuvoje išduodamas pažymas ir kitus tiekėjo pa […]
14) rengia ir kas trejus metus Europos Komisijai teikia šio įstatymo 98 straipsnio 2 dalyje nurodytą pirkimų stebėsenos ataskaitą;
15) Europos Komisijai teikia informaciją apie šio įstatymo 92 straipsnio 2 ir 3 dalyse nurodytas institucijas, taip pat apie nacionalines iniciatyvas, kurių imtasi siekia […]
16) Europos Komisijos prašymu perduoda šio įstatymo 96 straipsnyje nurodytas ataskaitas ar pagrindinę ataskaitose pateiktą informaciją;
17) kiekvienais metais Europos Komisijai teikia visų sprendimų, kuriuos priėmė teismas pagal šio įstatymo 106 straipsnio 2 dalį, kopijas ir tuos sprendimus paskelbia Cent […]
18) Centrinėje viešųjų pirkimų informacinėje sistemoje skelbia informaciją apie tarptautinio pirkimo vertės ribas, įskaitant informaciją apie patikslintas vertės ribas;
19) pagal savo kompetenciją vertina, kaip perkančiojoje organizacijoje vykdomas pirkimų organizavimas ir pirkimų vidaus kontrolė;
20) tvirtina šio įstatymo įgyvendinimo priežiūros vykdymo tvarkos aprašą.
21) atlieka kitų įstatymų nustatytas funkcijas.
2. Viešųjų pirkimų tarnyba turi teisę:
1) savarankiškai pasirinkti tikrinimo objektą, būdą, mastą ir laiką;
2) gauti iš perkančiosios organizacijos ar kitų asmenų informaciją ir dokumentus, reikalingus Viešųjų pirkimų tarnybos funkcijoms atlikti, taip pat laikinai, ne ilgiau ka […]
3) gauti perkančiosios organizacijos, Komisijos ar jos narių, pirkimo procedūrose dalyvaujančių ekspertų, kitų asmenų su pirkimu, įskaitant pirkimo sutarties vykdymą, sus […]
4) pateikti pirkimo dokumentus ir tiekėjų pasiūlymus papildomai ekspertizei;
5) įtarusi šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimus ir vadovaudamasi teisingumo ir protingumo kriterijais, įpareigoti juridinį asmenį sustabdyt […]
6) nustačiusi šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimus ir vadovaudamasi teisingumo ir protingumo kriterijais, įpareigoti juridinį asmenį nutrau […]
7) šiame įstatyme nustatytais atvejais duoti sutikimą perkančiajai organizacijai atlikti pirkimą neskelbiamų derybų būdu;
8) traukti administracinėn atsakomybėn šį įstatymą pažeidusius ir Viešųjų pirkimų tarnybos reikalavimų ar sprendimų nevykdančius asmenis;
9) nustačiusi šio įstatymo pažeidimus ar galimus Konkurencijos įstatymo pažeidimus, korupcijos apraiškas ar dokumentų klastojimą, medžiagą tolesniam tyrimui perduoti teis […]
10) gavusi kitų valstybių narių institucijų, perkančiųjų organizacijų ar tiekėjų paklausimą dėl šio įstatymo 37, 38, 39, 46, 47, 48, 50, 51 ir 57 straipsnių nuostatų taik […]
11) patvirtinti konkrečių prekių, paslaugų ar darbų techninėms specifikacijoms taikomus reikalavimus;
12) grąžinti perkančiajai organizacijai šio įstatymo reikalavimų neatitinkančius skelbimus Viešųjų pirkimų tarnybos nustatyta tvarka.
2^1. Skundo padavimas dėl sprendimo, kuriuo juridinis asmuo Viešųjų pirkimų tarnybos įpareigojamas pakeisti ar panaikinti sprendimą ar veiksmą prekių, paslaugų ar darbų į […]
>>> 3. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio [[2 dalies 6 punkte]] nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo motyvuoto perkančiosios organizacijos kreipimosi gavimo dienos ir šio sprendimo priėmimo dieną jį paskelbia Centrinėje viešųjų pirkimų informacinėje sistemoje. Jeigu perkančioji organizacija kartu su kreipimusi nepateikia visų būtinų dokumentų, Viešųjų pirkimų tarnyba ne vėliau kaip per 3 darbo dienas nuo perkančiosios organizacijos kreipimosi gavimo dienos gali paprašyti papildomų dokumentų, reikalingų sprendimui priimti, kuriuos perkančioji organizacija turi pateikti ne vėliau kaip per 20 darbo dienų nuo Viešųjų pirkimų tarnybos prašymo gavimo dienos. Perkančiajai organizacijai pateikus motyvuotą prašymą, Viešųjų pirkimų tarnyba šį terminą pratęsia perkančiosios organizacijos nurodytam laikotarpiui. Papildomų dokumentų pateikimo termino pratęsimo atvejų skaičius neribojamas. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio 2 dalies 6 punkte nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo papildomų dokumentų gavimo dienos. Jeigu perkančioji organizacija per nustatytą terminą nepateikia prašomų papildomų dokumentų, Viešųjų pirkimų tarnyba prašymo nenagrinėja, tačiau tai nekliudo perkančiajai organizacijai vėl kreiptis į Viešųjų pirkimų tarnybą su tuo pačiu prašymu dėl šio straipsnio 2 dalies 6 punkte nurodyto sutikimo. Jeigu per šioje dalyje nustatytą terminą Viešųjų pirkimų tarnyba nepateikia jokio atsakymo, laikoma, kad sutikimas gautas. Kreipimosi dėl šio straipsnio 2 dalies 6 punkte nurodytų sutikimų tvarką nustato Viešųjų pirkimų tarnyba.
4. Viešųjų pirkimų tarnyba, paskyrusi administracinę nuobaudą perkančiosios organizacijos valstybės tarnautojui ar darbuotojui arba gavusi informaciją apie teismo paskirt […]
5. Viešųjų pirkimų tarnyba nenagrinėja skundų ir pranešimų dėl galimų pirkimų ar pirkimo sutarčių vykdymo pažeidimų. Šiuose skunduose ir pranešimuose pateikta informacija […]
6. Šio straipsnio 1 dalies 4^2 punkte nurodytas žinių patikrinimas atliekamas, pirkimų specialisto pažymėjimas išduodamas, pažymėjimo galiojimo terminas pratęsiamas Viešų […]

Cited place: in the same article, shown above.

OLDER EDITION (2017-07-01) of the cited article:
95 straipsnis. Viešųjų pirkimų tarnybos kompetencija
1. Viešųjų pirkimų tarnyba atlieka šias funkcijas:
1) rengia ir (arba) priima šiame įstatyme nurodytus teisės aktus;
2) vykdo šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimų prevenciją, prižiūri, kaip laikomasi šių teisės aktų reikalavimų, įskaitant šių teisės aktų re […]
3) pagal savo kompetenciją nagrinėja administracinių nusižengimų bylas;
4) teikia metodinę pagalbą, rengia rekomendacijas ir gaires šio įstatymo taikymo ir įgyvendinimo, taip pat pirkimų planavimo ir jų atlikimo klausimais, moko perkančiąsias […]
5) renka, kaupia ir analizuoja informaciją apie pirkimus, sudarytas pirkimų sutartis, preliminariąsias sutartis ir pirkimo sutarčių įvykdymo rezultatus, pirkimų ginčus, n […]
6) analizuoja ir vertina pirkimų sistemą, pastebėjusi jos trūkumų, rengia ir šio įstatymo 92 straipsnio 1 dalyje nurodytai ministerijai teikia pasiūlymus, kaip ją tobulin […]
7) bendradarbiauja su Europos Komisija pirkimų teisės aktų taikymo klausimais;
8) persiunčia Europos Sąjungos leidinių biurui skelbti perkančiųjų organizacijų skelbimus ir užtikrina perkančiųjų organizacijų perduodamų kitų pranešimų ir informacijos  […]
9) koordinuoja informacijos į kitų valstybių narių institucijų, perkančiųjų organizacijų ar tiekėjų paklausimus dėl šio įstatymo 37, 38, 39, 46, 47, 48, 50, 51 ir 57 stra […]
10) administruoja Centrinę viešųjų pirkimų informacinę sistemą;
11) administruoja perkančiųjų organizacijų pagal šio įstatymo 91 straipsnio 1 dalį paskelbtą informaciją apie pirkimo sutarties neįvykdžiusius ar netinkamai ją įvykdžiusi […]
12) kiekvienais metais rengia ir Lietuvos Respublikos Vyriausybei teikia šio įstatymo 23 straipsnio 2 dalyje nurodytų pirkimų ataskaitą;
13) teikia ir nuolat atnaujina Europos Komisijos informacinėje dokumentų saugykloje „e-Certis“ skelbiamą informaciją apie Lietuvoje išduodamas pažymas ir kitus tiekėjo pa […]
14) rengia ir kas trejus metus Europos Komisijai teikia šio įstatymo 98 straipsnio 2 dalyje nurodytą pirkimų stebėsenos ataskaitą;
15) Europos Komisijai teikia informaciją apie šio įstatymo 92 straipsnio 2 ir 3 dalyse nurodytas institucijas, taip pat apie nacionalines iniciatyvas, kurių imtasi siekia […]
16) Europos Komisijos prašymu perduoda šio įstatymo 96 straipsnyje nurodytas ataskaitas ar pagrindinę ataskaitose pateiktą informaciją;
17) kiekvienais metais Europos Komisijai teikia visų sprendimų, kuriuos priėmė teismas pagal šio įstatymo 106 straipsnio 2 dalį, kopijas ir tuos sprendimus paskelbia Cent […]
18) Centrinėje viešųjų pirkimų informacinėje sistemoje skelbia informaciją apie tarptautinio pirkimo vertės ribas, įskaitant informaciją apie patikslintas vertės ribas;
19) atlieka kitų įstatymų nustatytas funkcijas.
2. Viešųjų pirkimų tarnyba turi teisę:
1) savarankiškai pasirinkti tikrinimo objektą, būdą, mastą ir laiką;
2) gauti iš perkančiosios organizacijos ar kitų asmenų su pirkimu, įskaitant pirkimo sutarties vykdymą, susijusią informaciją ir dokumentus, reikalingus Viešųjų pirkimų tarnybos funkcijoms atlikti, taip pat laikinai, ne ilgiau kaip 30 dienų, paimti iš perkančiosios organizacijos ar kitų asmenų šių dokumentų originalus, įforminusi tai dokumentų poėmio aktu. Prireikus šis terminas gali būti pratęstas dar 30 dienų;
3) gauti perkančiosios organizacijos, Komisijos ar jos narių, pirkimo procedūrose dalyvaujančių ekspertų, kitų asmenų su pirkimu, įskaitant pirkimo sutarties vykdymą, susijusių veiksmų ir sprendimų paaiškinimus;
4) pateikti pirkimo dokumentus ir tiekėjų pasiūlymus papildomai ekspertizei;
5) įtarusi šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimus ir vadovaudamasi teisingumo ir protingumo kriterijais, įpareigoti perkančiąją organizaciją sustabdyti pirkimo procedūras iki perkančiosios organizacijos pateiktų dokumentų ir sprendimų įvertinimo, o nustačiusi šiuos pažeidimus, – įpareigoti perkančiąją organizaciją nutraukti pirkimo procedūras, pakeisti ar panaikinti neteisėtus sprendimus ar veiksmus;
6) šiame įstatyme nustatytais atvejais duoti sutikimą perkančiajai organizacijai atlikti pirkimą neskelbiamų derybų būdu;
7) traukti administracinėn atsakomybėn šį įstatymą pažeidusius ir Viešųjų pirkimų tarnybos reikalavimų ar sprendimų nevykdančius asmenis;
8) nustačiusi šio įstatymo pažeidimus ar galimus Konkurencijos įstatymo pažeidimus, korupcijos apraiškas ar dokumentų klastojimą, medžiagą tolesniam tyrimui perduoti teisėsaugos institucijoms ar kitoms valstybės institucijoms nagrinėti pagal kompetenciją;
9) nustačiusi šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimus, gindama viešąjį interesą, kreiptis į teismą dėl pirkimo sutarties ar preliminariosios sutarties pripažinimo negaliojančia ir (arba) alternatyvių sankcijų taikymo;
10) gavusi kitų valstybių narių institucijų, perkančiųjų organizacijų ar tiekėjų paklausimą dėl šio įstatymo 37, 38, 39, 46, 47, 48, 50, 51 ir 57 straipsnių nuostatų taikymo, persiųsti jį Lietuvos valstybės institucijoms, įstaigoms ar viešiesiems juridiniams asmenims, kurie pagal kompetenciją turi suteikti reikiamą informaciją;
11) patvirtinti konkrečių prekių, paslaugų ar darbų techninėms specifikacijoms taikomus reikalavimus;
12) grąžinti perkančiajai organizacijai šio įstatymo reikalavimų neatitinkančius skelbimus Viešųjų pirkimų tarnybos nustatyta tvarka.
3. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio 2 dalies 6 punkte nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo motyvuoto perkančiosios organizac […]
4. Viešųjų pirkimų tarnyba, paskyrusi administracinę nuobaudą perkančiosios organizacijos valstybės tarnautojui ar darbuotojui, ne vėliau kaip per vieną darbo dieną nuo s […]
5. Viešųjų pirkimų tarnyba nenagrinėja skundų ir pranešimų dėl galimų pirkimų ar pirkimo sutarčių vykdymo pažeidimų. Šiuose skunduose ir pranešimuose pateikta informacija […]

OLDER EDITION (2017-07-01) of the citing provision (95 str. 3 d.):
3. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio 2 dalies 6 punkte nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo motyvuoto perkančiosios organizacijos kreipimosi gavimo dienos ir šio sprendimo priėmimo dieną jį paskelbia Centrinėje viešųjų pirkimų informacinėje sistemoje. Jeigu perkančioji organizacija kartu su kreipimusi nepateikia visų būtinų dokumentų, Viešųjų pirkimų tarnyba ne vėliau kaip per 3 darbo dienas nuo perkančiosios organizacijos kreipimosi gavimo dienos gali paprašyti papildomų dokumentų, reikalingų sprendimui priimti, kuriuos perkančioji organizacija turi pateikti ne vėliau kaip per 20 darbo dienų nuo Viešųjų pirkimų tarnybos prašymo gavimo dienos. Perkančiajai organizacijai pateikus motyvuotą prašymą, Viešųjų pirkimų tarnyba šį terminą pratęsia perkančiosios organizacijos nurodytam laikotarpiui. Papildomų dokumentų pateikimo termino pratęsimo atvejų skaičius neribojamas. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio 2 dalies 6 punkte nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo papildomų dokumentų gavimo dienos. Jeigu perkančioji organizacija per nustatytą terminą nepateikia prašomų papildomų dokumentų, Viešųjų pirkimų tarnyba prašymo nenagrinėja, tačiau tai nekliudo perkančiajai organizacijai vėl kreiptis į Viešųjų pirkimų tarnybą su tuo pačiu prašymu dėl šio straipsnio 2 dalies 6 punkte nurodyto sutikimo. Jeigu per šioje dalyje nustatytą terminą Viešųjų pirkimų tarnyba nepateikia jokio atsakymo, laikoma, kad sutikimas gautas. Kreipimosi dėl šio straipsnio 2 dalies 6 punkte nurodytų sutikimų tvarką nustato Viešųjų pirkimų tarnyba.

### 11615c99dca3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 6 punkte“ veda į  viešųjų pirkimų įstatymas 95 str. 2 d. 6 p., bet tekstas, kuris ten buvo 2017-07-01 redakcijoje, dabar yra 95 str. 2 d. 7 p.
Reference: „2 dalies 6 punkte“ at 95 str. 3 d.

### 9529f0a5434d
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 6 punkte“ veda į  viešųjų pirkimų įstatymas 95 str. 2 d. 6 p., bet tekstas, kuris ten buvo 2017-07-01 redakcijoje, dabar yra 95 str. 2 d. 7 p.
Reference: „2 dalies 6 punkte“ at 95 str. 3 d.

### bd25b47dd4e5
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 6 punkte“ veda į  viešųjų pirkimų įstatymas 95 str. 2 d. 6 p., bet tekstas, kuris ten buvo 2017-07-01 redakcijoje, dabar yra 95 str. 2 d. 7 p.
Reference: „2 dalies 6 punkte“ at 95 str. 3 d.

### fa7d8be63a41
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 6 punkte“ veda į  viešųjų pirkimų įstatymas 95 str. 2 d. 6 p., bet tekstas, kuris ten buvo 2017-07-01 redakcijoje, dabar yra 95 str. 2 d. 7 p.
Reference: „2 dalies 6 punkte“ at 95 str. 3 d.

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilygi
Citing article, whole:
3 straipsnis. Karių savanorių apdovanojimų prilyginimas valstybiniams
apdovanojimams
1. Lietuvos Laisvės Kovos Sąjūdžio pasižymėjimo ženklai prilyginami valstybiniams apdovanojimams tokia tvarka:
1) Laisvės Kovos Kryžius 1-ojo laipsnio, Laisvės Kovos Kryžius 1-ojo laipsnio su kardais, Laisvės Kovos Kryžius 1-ojo laipsnio su ąžuolo lapais, Laisvės Kovos Kryžius 1-ojo laipsnio su kardais ir ąžuolo lapais, Laisvės Kovos Kryžius 1-os rūšies 1-ojo laipsnio, Laisvės Kovos Kryžius 2-os rūšies 1-ojo laipsnio - Vyčio Kryžiaus 1-ojo laipsnio ordinui;
2) Laisvės Kovos Kryžius 2-ojo laipsnio, Laisvės Kovos Kryžius 2-ojo laipsnio su kardais, Laisvės Kovos Kryžius 2-ojo laipsnio su ąžuolo lapais, Laisvės Kovos Kryžius 2-ojo laipsnio su kardais ir ąžuolo lapais, Laisvės Kovos Kryžius 1-os rūšies 2-ojo laipsnio, Laisvės Kovos Kryžius 2-os rūšies 2-ojo laipsnio - Vyčio Kryžiaus 2-ojo laipsnio ordinui;
3) Laisvės Kovos Kryžius 3-iojo laipsnio, Laisvės Kovos Kryžius 3-iojo laipsnio su kardais, Laisvės Kovos Kryžius 3-iojo laipsnio su ąžuolo lapais, Laisvės Kovos Kryžius 3-iojo laipsnio su kardais ir ąžuolo lapais, Laisvės Kovos Kryžius 1-os rūšies 3-iojo laipsnio, Laisvės Kovos Kryžius 2-os rūšies 3-iojo laipsnio - Vyčio Kryžiaus 3-iojo laipsnio ordinui;
4) Laisvės Kovos Kryžiaus medalis 1-os rūšies, Laisvės Kovos Kryžiaus medalis 2-os rūšies - Vyčio Kryžiaus 4-ojo laipsnio ordinui.
2. Asmenims, kuriems buvo suteiktas Laisvės Kovos Karžygio garbės vardas, suteikiamas Vyčio Kryžiaus 1-ojo laipsnio ordinas.
>>> 3. Asmenys, apdovanoti Lietuvos Laisvės Kovos Sąjūdžio pasižymėjimo ženklais, prilyginami apdovanotiesiems pagal Ordinų, medalių ir kitų pasižymėjimo ženklų įstatymą.
4. Atskirų 1944-1949 m. partizanų apygardų, taip pat 1941 m. birželio sukilimo, Vietinės rinktinės ir Tėvynės apsaugos rinktinės vadovybių teiktų pasižymėjimo ženklų prilyginimo Lietuvos Respublikos medaliams ir kitiems pasižymėjimo ženklams tvarką nustato Vyriausybė.

### 583077051b83
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas
Register: the cited law is not in force since 2003-01-16.

---

## Lietuvos Respublikos ikiteisminio administracinių ginčų nagrinėjimo tvarkos įstatymas
Citing article, whole:
5 straipsnis. Lietuvos administracinių ginčų komisijos ir jos teritorinių padalinių kompetencija
1. Lietuvos administracinių ginčų komisija nagrinėja skundus (prašymus) dėl centrinių valstybinio administravimo subjektų priimtų individualių administracinių aktų ir veiksmų (neveikimo) teisėtumo, taip pat dėl šių subjektų vilkinimo atlikti jų kompetencijai priskirtus veiksmus. Lietuvos administracinių ginčų komisija taip pat nagrinėja skundus (prašymus) dėl teritorinių valstybinio administravimo subjektų ir savivaldybių administravimo subjektų, esančių jos veiklos teritorijoje, priimtų individualių administracinių aktų ir veiksmų (neveikimo) teisėtumo, taip pat dėl šių subjektų vilkinimo atlikti jų kompetencijai priskirtus veiksmus. Lietuvos administracinių ginčų komisija privaloma ikiteismine tvarka nagrinėja skundus (prašymus) dėl Asmens su negalia teisių apsaugos agentūros prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos (toliau – Agentūra) individualių administracinių aktų ir veiksmų (neveikimo) teisėtumo, taip pat dėl Agentūros vilkinimo atlikti jos kompetencijai priskirtus veiksmus.
2. Lietuvos administracinių ginčų komisijos teritoriniai padaliniai nagrinėja skundus (prašymus) dėl teritorinių valstybinio administravimo subjektų ir savivaldybių administravimo subjektų, esančių jų veiklos teritorijoje, priimtų individualių administracinių aktų ir veiksmų (neveikimo) teisėtumo, taip pat dėl šių subjektų vilkinimo atlikti jų kompetencijai priskirtus veiksmus.
3. Lietuvos administracinių ginčų komisija ir jos teritoriniai padaliniai nesprendžia:
>>> 1) Lietuvos Respublikos administracinių bylų teisenos įstatymo 18 straipsnyje, [[20 straipsnio 2, 3, 4 dalyse]] ir 21 straipsnio 1 ir 3 dalyse nurodytų administracinių ginčų (bylų);
2) administracinių ginčų (toliau – ginčai), kuriems nagrinėti įstatymai nustato kitokią ikiteisminio ginčų nagrinėjimo tvarką.
4. Lietuvos administracinių ginčų komisijos ar jos teritorinio padalinio narys, nepažeisdamas šiame ir kituose įstatymuose nustatytų reikalavimų, turi įgaliojimus nagrinėti visas bylas, priskirtas Lietuvos administracinių ginčų komisijos ir jos teritorinių padalinių kompetencijai.
5. Lietuvos administracinių ginčų komisija ir jos teritoriniai padaliniai, nagrinėdami skundus (prašymus), nei žalos, nei bylos šalių turėtų išlaidų atlyginimo klausimų nesprendžia.

Cited law (Lietuvos Respublikos administracinių bylų teisenos įstatymas), 20 straipsnis today:
20 straipsnis. Regionų administracinio teismo kompetencija
1. Regionų administracinis teismas yra pirmoji instancija administracinėms byloms, nurodytoms šio įstatymo 17 straipsnyje, išskyrus bylas, nurodytas šio įstatymo 17 straipsnio 1 dalies 11, 13 ir 14 punktuose.
2. Netaikant išankstinio nagrinėjimo ne teismo tvarka procedūros, Regionų administracinis teismas, kaip pirmosios instancijos teismas, nagrinėja šias bylas:
1) dėl norminių administracinių aktų, kuriuos priėmė teritoriniai ar savivaldybių administravimo subjektai, teisėtumo;
2) pagal savivaldybių tarybų prašymus dėl jų teisių pažeidimo, kai atsakovai yra valstybiniai administravimo subjektai;
3) pagal Vyriausybės atstovo pareiškimus dėl savivaldybių institucijų ir jų pareigūnų teisės aktų, prieštaraujančių Konstitucijai ir įstatymams, dėl įstatymų ir Vyriausybės nutarimų (sprendimų) nevykdymo, dėl teisės aktų ar veiksmų, pažeidžiančių gyventojų ir organizacijų teises, teisėtumo;
4) dėl žalos, atsiradusios dėl valstybinio administravimo subjektų ir savivaldybių administravimo subjektų neteisėtų veiksmų, atlyginimo (Civilinio kodekso 6.271 straipsnis);
5) dėl tarnybinių ginčų, kai viena ginčo šalis yra valstybės tarnautojas ar pareigūnas, taip pat ginčų, kylančių dėl materialinės atsakomybės ir regreso (atgręžtinio reikalavimo) teisės įgyvendinimo pagal Valstybės tarnybos įstatymą;
6) dėl Vyriausiosios tarnybinės etikos komisijos sprendimų ir šios komisijos kreipimųsi dėl tarnybos santykių su valstybės tarnautojais nutraukimo;
7) dėl Seimo kontrolieriaus pareiškimų dėl tarnybos santykių su valstybės tarnautojais nutraukimo;
8) dėl užsieniečių skundų dėl atsisakymo išduoti leidimą gyventi ar dirbti Lietuvoje ar tokio leidimo panaikinimo, dėl leidimų gyventi Lietuvoje pakeitimo, dėl skundų dėl prieglobsčio nesuteikimo ar panaikinimo, taip pat dėl perkeliamųjų asmenų skundų dėl perkeliamojo asmens statuso nesuteikimo ar panaikinimo;
9) pagal ypatingos valstybinės svarbos projektus įgyvendinančių institucijų pareiškimus dėl žemės paėmimo visuomenės poreikiams teisės akto teisėtumo.
3. Regionų administracinis teismas pirmąja instancija taip pat nagrinėja skundus (prašymus) dėl Lietuvos administracinių ginčų komisijos, jos teritorinių padalinių ir Mokestinių ginčų komisijos prie Lietuvos Respublikos Vyriausybės, o įstatymų nustatytais atvejais – ir dėl kitų išankstinio ginčų nagrinėjimo ne teismo tvarka institucijų priimtų sprendimų.

### 92374b9b0f8f
Tool says: the cited place does not exist in the other law.
Details: „20 straipsnio 2, 3, 4 dalyse“ → Lietuvos Respublikos administracinių bylų teisenos įstatymas 20 str. 4 d.
Reference: „20 straipsnio 2, 3, 4 dalyse“ at 5 str. 3 d. 1 p.

---

## Lietuvos Respublikos žemės ūkio įmonių turto privatizavimo įstatymas
Citing article, whole:
7 straipsnis. Privatizavimo organų sistema
>>> ¶1 Žemės ūkio įmonių turto privatizavimo organų sistemą sudaro
¶2 apylinkių agrarinės reformos tarnybos, rajonų privatizavimo
¶3 komisijos, rajonų valdybos, Agrarinės reformos komisija prie
¶4 Lietuvos Respublikos Vyriausybės ir Centrinė privatizavimo
¶5 komisija. Šių organų funkcijas ir kompetenciją nustato Lietuvos
¶6 Respublikos Vyriausybė.

### b4c9b3e0b9b2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Centrinė privatizavimo komisija“, kuri paskutinį teisės aktą registre priėmė 2013-12-20
Register: „Centrinė privatizavimo komisija“ adopted 76 acts, the first 1991-06-21, the last 2013-12-20.

---

## Lietuvos Respublikos teisėjų valstybinių pensijų įstatymas
Citing article, whole:
4 straipsnis. Atvejai, kai teisėjo valstybinė pensija neskiriama, o paskirtoji nemokama
¶1 Teisėjų valstybinė pensija neskiriama, o paskirtoji nemokama, jei:
1) teisėjo įgaliojimai nutrūko apkaltos proceso tvarka;
2) teisėjas atleidžiamas iš teisėjo pareigų, nes savo poelgiu pažemino teisėjo vardą;
3) įsiteisėja asmenį apkaltinęs teismo nuosprendis (neatsižvelgiant į atleidimą nuo bausmės atlikimo, vėlesnį teistumo išnykimą ar panaikinimą);
4) asmuo gauna kitos valstybės pensiją;
>>> 5) asmuo dirbo arba tarnavo Valstybinių pensijų įstatymo [[11 straipsnio 4 dalies 1–8 punktuose]] išvardytose struktūrose. Šiais atvejais asmens teisė gauti teisėjo valstybinę pensiją nustatoma remiantis Valstybinių pensijų įstatymo [[11 straipsnio 5 dalyje]] nustatyta tvarka patvirtintu tarnybų ir pareigų sąrašu;
6) asmuo turi pajamų, nuo kurių skaičiuojamos ir mokamos valstybinio socialinio pensijų draudimo įmokos, arba gauna valstybinio socialinio draudimo ligos (įskaitant ir darbdavio mokamas ligos dienomis), motinystės, tėvystės, motinystės (tėvystės), profesinės reabilitacijos pašalpas ar nedarbo socialinio draudimo išmokas.
¶2 2007-10-22, Žin., 2007, Nr. 110-4511 (2007-10-25); Žin., 2011, Nr. 33-0 (2011-03-19), i. k. 1071000NUTARG077101

Cited law (Lietuvos Respublikos valstybinių pensijų įstatymas), 11 straipsnis today:
11 straipsnis. Teisė į nukentėjusiųjų asmenų valstybines pensijas
1. Teisę į nukentėjusiųjų asmenų valstybines pensijas turi asmenys, kuriems pripažintas atitinkamas teisinis statusas pagal Lietuvos Respublikos nepriklausomybės gynėjų ir kitų nukentėjusių nuo 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos asmenų teisinio statuso pripažinimo įstatymą arba pagal Lietuvos Respublikos asmenų, nukentėjusių nuo 1939–1990 metų okupacijų, teisinio statuso įstatymą:
1) Lietuvos Respublikos nepriklausomybės gynėjai, nukentėję nuo 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos, (toliau – Nepriklausomybės gynėjai);
2) politiniai kaliniai, tremtiniai ir buvę beglobiai vaikai;
3) asmenys, Antrojo pasaulinio karo metais išvežti priverstiniams darbams (taip pat tuo metu jiems gimę ar kartu su jais buvę nepilnamečiai šeimos nariai) arba buvę getuose, koncentracijos ar kitokio tipo prievartinėse stovyklose;
4) asmenys, dalyvavę likviduojant Černobylio atominės elektrinės avarijos padarinius (išskyrus Slavutičiaus miesto Ukrainoje statytojus);
5) asmenys, pripažinti invalidais būtinosios karinės tarnybos ar karinių mokymų sovietinėje armijoje (1945-07-22–1991-12-31) metu arba vėliau pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais; iki 2005 m. birželio 30 d. – invalidais) dėl ligų, susijusių su karine tarnyba;
6) asmenys, būtinosios karinės tarnybos ar karinių mokymų sovietinėje armijoje metu atlikę tarnybą Afganistane;
7) asmenys, pagal Sovietų Sąjungos ir nacistinės Vokietijos 1941 m. sausio 10 d. susitarimą dėl gyventojų mainų atkelti į Lietuvą (nukentėjusiojo asmens teisinis statusas pripažintas pagal Asmenų, nukentėjusių nuo 1939–1990 metų okupacijų, teisinio statuso įstatymo 5^1 straipsnio 1 dalies 1 punktą);
8) asmenys, kurie nukentėjo nuo minų ir sprogmenų ir kurie iki 2005 m. birželio 30 d. buvo pripažinti I, II ar III grupės invalidais nuo vaikystės dėl sužeidimo, kontūzijos arba suluošinimo, susijusių su kovos veiksmais Antrojo pasaulinio karo metais arba su šio karo padariniais;
9) asmenų, žuvusių dėl 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos, tėvai (įtėviai).
2. Teisę į nukentėjusiųjų asmenų valstybines pensijas turi:
1) asmenų, žuvusių pasipriešinimo 1940–1990 metų okupacijoms (rezistencijos) veiksmų metu, taip pat nužudytų ir mirusių neteisėto kalinimo ar tremties metu, tėvai (įtėviai);
2) asmenų, žuvusių ar mirusių būtinosios karinės tarnybos ar karinių mokymų sovietinėje armijoje (1945-07-22–1991-12-31) metu arba vėliau dėl ligų, susijusių su karine tarnyba, tėvai (įtėviai);
3) pasipriešinimo 1940–1990 metų okupacijoms dalyvių, žuvusių kovos lauke ginkluoto susirėmimo, sulaikymo, suėmimo ar okupacinės valdžios vykdytų slaptų operacijų, baudžiamųjų akcijų metu, GULAG’o politinių kalinių sukilimų ar streikų malšinimo metu, nužudytų ar mirusių tardymo ar kalinimo metu, nuteistų mirties bausme, jeigu bausmė įvykdyta, našlės (-iai) (toliau – žuvusių pasipriešinimo dalyvių sutuoktiniai), taip pat jų vaikai (įvaikiai), jeigu jie tėvų (įtėvių) mirties metu buvo nepilnamečiai, ir politinių kalinių vaikai (įvaikiai), jeigu jie abiejų kalinčių tėvų (įtėvių) mirties metu (taip pat jeigu vienas iš tėvų (įtėvių) buvo miręs, ištremtas arba dingęs be žinios, o kitas kalėjo) buvo nepilnamečiai, (toliau kartu – tremtinių ir politinių kalinių vaikai).
3. Getų, koncentracijos ar kitokio tipo stovyklų sąrašą tvirtina Lietuvos gyventojų genocido ir rezistencijos tyrimo centro direktorius.

### 41e65bf569c0
Tool says: the cited place does not exist in the other law.
Details: „11 straipsnio 4 dalies 1–8 punktuose“ → Lietuvos Respublikos valstybinių pensijų įstatymas 11 str. 4 d.
Reference: „11 straipsnio 4 dalies 1–8 punktuose“ at 4 str. 1 d. 5 p.

### 84e8f297d983
Tool says: the cited place does not exist in the other law.
Details: „11 straipsnio 5 dalyje“ → Lietuvos Respublikos valstybinių pensijų įstatymas 11 str. 5 d.
Reference: „11 straipsnio 5 dalyje“ at 4 str. 1 d. 5 p.

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
3 straipsnis. Lietuvos valstybinio komercinio banko restruktūrizavimas
>>> ¶1 Vyriausybė restruktūrizuoja Lietuvos valstybinį komercinį banką Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymo nustatyta tvarka, tik anuliavus pagal Komercinių bankų įstatymo [[34 straipsnio 6 dalį]] šio banko akcinį kapitalą.

### 4acd6cbc3bd5
Tool says: a law that is no longer in force is cited.
Details: „34 straipsnio 6 dalį“ → Lietuvos Respublikos komercinių bankų įstatymas komercinių bankų įstatymo
Reference: „34 straipsnio 6 dalį“ at 3 str. 1 d.
Register: the cited law is not in force since 2004-05-01.

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
3 straipsnis. Laisvės gynėjo kario savanorio teisinio statuso pripažinimas
1. Laisvės gynėjo kario savanorio teisinis statusas pripažįstamas:
>>> 1) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, vadovaudamiesi 1990 m. liepos 17 d. Lietuvos Respublikos laikinuoju krašto apsaugos įstatymu Nr. I-384 ir 1990 m. lapkričio 20 d. Lietuvos Respublikos krašto apsaugos tarnybos įstatymu Nr. I-798, tarnavo Lietuvos Respublikos Vyriausybės 1990 m. balandžio 25 d. nutarimu Nr. 125 „Dėl kai kurių departamentų prie Lietuvos Respublikos Vyriausybės“ įkurtame Krašto apsaugos departamente prie Lietuvos Respublikos Vyriausybės, Krašto apsaugos departamento struktūriniuose padaliniuose, įgyvendindami krašto apsaugos koncepciją, kūrė ir formavo krašto apsaugos sistemą, gynė krašto teritoriją, saugojo valstybės sieną, svarbius valstybinius, ūkio ir kitus civilinius objektus, taip pat štabų darbuotojams;
2) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, tarnavo Savanoriškojoje krašto apsaugos tarnyboje, įkurtoje 1991 m. sausio 17 d. Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymu Nr. I-958, ir įgyvendino Savanoriškosios krašto apsaugos tarnybos tikslus: rengė krašto apsaugos specialistus; saugojo svarbius valstybinius, ūkio objektus; padėjo likviduoti ekologinių katastrofų, stichinių nelaimių padarinius; esant būtinybei, padėjo pasienio apsaugos tarnyboms saugoti pasienį, o policijai – užtikrinti viešąją tvarką, palaikyti visuomenės rimtį ir saugumą; gresiant valstybės saugumui, vykdė teritorinę krašto gynybą; pagal Lietuvos Respublikos Vyriausybės atskirus nutarimus atliko valstybines užduotis, taip pat štabų darbuotojams.
2. Laisvės gynėjo kario savanorio teisinis statusas pripažįstamas asmeniui ir po jo mirties.

### bd854627e8da
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-05-27: Lietuvos Respublikos krašto apsaugos tarnybos įstatymas
Register: the cited law is not in force since 1998-05-27.

---

## Lietuvos Respublikos užimtumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
37 straipsnis. Profesinis mokymas
1. Užimtų asmenų, kuriems Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka nustatoma, kad dėl įmonės reorganizavimo, restruktūrizavimo, mod […]
2. Bedarbių ar užimtų asmenų profesinis mokymas vykdomas profesinio mokymo teikėjo, kurį pasirenka pats bedarbis ar užimtas asmuo, o jeigu sudaryta trišalė sutartis, – su […]
3. Profesinis mokymas pagal kvalifikaciją suteikiančias programas, kurios nėra įtrauktos į Studijų, mokymo programų ir kvalifikacijų registrą, gali būti organizuojamas ir […]
4. Bedarbių ar užimtų asmenų profesinis mokymas gali būti finansuojamas iš šių šaltinių:
1) valstybės biudžeto lėšų;
2) Europos Sąjungos struktūrinių fondų ir Europos prisitaikymo prie globalizacijos padarinių fondo lėšų;
3) darbdavių lėšų;
4) kitų šaltinių.
5. Bedarbiams ar užimtiems asmenims bendrai skiriama lėšų suma iš šio straipsnio 4 dalies 1 ir 2 punktuose nurodytų šaltinių negali viršyti 5 Lietuvos Respublikos Vyriaus […]
6. Bedarbiams per visą profesinio mokymosi laikotarpį kartą per mėnesį mokama mokymo stipendija, atsižvelgiant į lankytas valandas. Mokymo stipendijos dydis bedarbio pasi […]
7. Kelionės, apgyvendinimo, privalomojo sveikatos tikrinimo ir skiepijimo nuo užkrečiamųjų ligų išlaidų apmokėjimo bedarbiams sąlygas ir tvarką nustato Lietuvos Respublik […]
8. Kompensuojamos apgyvendinimo išlaidos negali viršyti daugiau kaip 35 procentų Lietuvos Respublikos Vyriausybės patvirtintos bazinės socialinės išmokos dydžio už vieną  […]
9. Kai bedarbis, dalyvaujantis profesiniame mokyme (išskyrus įdarbinimą pagal pameistrystės darbo sutartį), suderinęs su profesinio mokymo teikėju darbo ir mokymosi laiką […]
10. Bedarbių ir užimtų asmenų profesinis mokymas pagal šio straipsnio nuostatas pakartotinai gali būti organizuojamas pagal kitą mokymo programą ir ne anksčiau kaip po 3  […]
1) dėl sveikatos būklės asmuo negali dirbti pagal įgytą kvalifikaciją ir (ar) kompetenciją;
2) asmuo neturi teisės dirbti pagal įgytą kompetenciją neturėdamas teisės aktuose nurodyto kvalifikacijos pažymėjimo;
3) neturi teisės mokytis pagal formaliojo profesinio mokymo programos modulį, prieš tai neįgijęs kompetencijos pagal kitą formaliojo profesinio mokymo programos modulį.
11. Užimtumo tarnybai privalo atlyginti:
1) bedarbis, be svarbių priežasčių nevykdantis šio straipsnio 1 dalyje nurodytose sutartyse nustatytų įsipareigojimų, išskyrus įsipareigojimą nenutraukti darbo sutarties  […]
2) bedarbis, be svarbių priežasčių nevykdantis šio straipsnio 1 dalyje nurodytose sutartyse nustatytų įsipareigojimų nenutraukti darbo sutarties 6 mėnesius arba 6 mėnesiu […]
3) užimtas asmuo, be svarbių priežasčių nevykdantis šio straipsnio 1 dalyje nurodytose sutartyse nustatytų įsipareigojimų, išskyrus įsipareigojimą nenutraukti darbo sutar […]
4) užimtas asmuo, be svarbių priežasčių nevykdantis šio straipsnio 1 dalyje nurodytose sutartyse nustatyto įsipareigojimo nenutraukti darbo sutarties 6 mėnesius arba 6 mė […]
12. Užimtumo tarnybai jos patirtų šio straipsnio 13 dalyje nurodytų išlaidų neturi atlyginti be svarbių priežasčių nevykdantys šio straipsnio 1 dalyje nurodytose sutartys […]
13. Atlyginamos šios su profesiniu mokymu susijusios Užimtumo tarnybos patirtos išlaidos:
1) profesinio mokymo paslaugų;
2) mokymo stipendijos mokėjimo;
3) kelionės į profesinio mokymo vietą ir atgal;
4) apgyvendinimo;
5) privalomojo sveikatos tikrinimo ir skiepijimo nuo užkrečiamųjų ligų.
14. Šio straipsnio 13 dalyje nurodytos su profesiniu mokymu susijusios išlaidos, kurių šio straipsnio 1 dalyje nurodytas sutartis sudariusios šalys sutartyse nustatytais  […]
15. Svarbiomis priežastimis, kurioms esant bedarbis neprivalo atlyginti Užimtumo tarnybai visų jos patirtų šio straipsnio 13 dalyje nurodytų išlaidų, ir svarbiomis prieža […]
1) bedarbio ar užimto asmens liga, sužalojimas, nėštumas likus 70 kalendorinių dienų iki gimdymo, gimdymas ir 56 kalendorinės dienos po gimdymo (komplikuoto gimdymo atvej […]
2) darbo sutarties nutraukimas darbuotojo iniciatyva dėl svarbių priežasčių, darbdavio iniciatyva be darbuotojo kaltės, nesant darbo sutarties šalių valios, darbdavio ban […]
3) darbo sutarties nutraukimas šios dalies 2 punkte nenurodytais pagrindais arba individualios veiklos nutraukimas, kai bedarbis ar užimtas asmuo per 30 darbo dienų nuo d […]
4) darbo sutarties nutraukimas, kai trišalėje sutartyje nustatytų įsipareigojimų vykdymas perleidžiamas trečiajam asmeniui, jeigu yra bedarbio ar užimto asmens, Užimtumo  […]
16. Svarbiomis priežastimis, kurioms esant darbdavys neprivalo atlyginti Užimtumo tarnybai visų jos patirtų šio straipsnio 13 dalyje nurodytų išlaidų, laikoma:
1) darbo sutarties nutraukimas, kai darbdavys pripažįsta, kad išbandymo rezultatai nepatenkinami, arba darbuotojas nutraukia darbo sutartį per išbandymo laikotarpį, darbuotojo iniciatyva dėl svarbių priežasčių arba be svarbių priežasčių, darbdavio iniciatyva dėl darbuotojo kaltės, nesant darbo sutarties šalių valios;
>>> 2) darbo sutarties nutraukimas šios dalies [[1 punkte]] nenurodytais pagrindais, kai bedarbis ar užimtas asmuo per 30 darbo dienų nuo darbo sutarties nutraukimo dienos pradeda dirbti pagal darbo sutartį arba vykdyti individualią veiklą pagal įgytą ar patobulintą kvalifikaciją, o bendra darbo pagal darbo sutartį ir (ar) individualios veiklos trukmė yra ne trumpesnė kaip 6 mėnesiai;
3) darbo sutarties nutraukimas, kai trišalėje sutartyje nustatytų įsipareigojimų vykdymas perleidžiamas trečiajam asmeniui, jeigu yra bedarbio ar užimto asmens, Užimtumo tarnybos, darbdavio ir trečiojo asmens rašytinis susitarimas.

Cited place: in the same article, shown above.

OLDER EDITION (2022-04-01) of the cited article:
37 straipsnis. Profesinis mokymas
1. Bedarbių ir užimtų asmenų profesinis mokymas pagal formaliojo profesinio mokymo programas organizuojamas trišalėje arba dvišalėje sutartyje numatytomis sąlygomis. Triš […]
2. Bedarbių ar užimtų asmenų profesinis mokymas pagal neformaliojo suaugusiųjų švietimo programas organizuojamas trišalėje arba dvišalėje sutartyje numatytomis sąlygomis. […]
3. Bedarbių ar užimtų asmenų profesinis mokymas vykdomas profesinio mokymo teikėjo, kurį pasirenka pats bedarbis ar užimtas asmuo, o kai sudaryta trišalė sutartis, – sude […]
4. Profesinis mokymas pagal programas, kurios suteikia kvalifikaciją darbui naudojant technologijas ir nėra įtrauktos į Studijų, mokymo programų ir kvalifikacijų registrą […]
5. Bedarbių ar užimtų asmenų profesinis mokymas gali būti finansuojamas iš šių šaltinių:
1) valstybės biudžeto lėšų;
2) Europos Sąjungos struktūrinių fondų ir Europos prisitaikymo prie globalizacijos padarinių fondo lėšų;
3) darbdavių lėšų;
4) kitų šaltinių.
6. Bedarbiams ar užimtiems asmenims bendrai skiriama lėšų suma iš šio straipsnio 5 dalies 1 ir 2 punktuose nurodytų šaltinių negali viršyti 4,65 Lietuvos Respublikos Vyri […]
7. Bedarbiams per visą profesinio mokymosi laikotarpį kartą per mėnesį mokama mokymo stipendija, atsižvelgiant į lankytas valandas. Mokymo stipendijos dydis bedarbio pasi […]
8. Kelionės, apgyvendinimo, privalomojo sveikatos tikrinimo ir skiepijimo nuo užkrečiamųjų ligų apmokėjimo bedarbiams sąlygas ir tvarką nustato Lietuvos Respublikos Vyria […]
9. Kompensuojamos apgyvendinimo išlaidos negali viršyti daugiau kaip 15 procentų Lietuvos Respublikos Vyriausybės patvirtintos bazinės socialinės išmokos dydžio už vieną  […]
10. Kai bedarbis, dalyvaujantis profesiniame mokyme (išskyrus įdarbinimą pagal pameistrystės darbo sutartį), pradeda šio įstatymo 3 straipsnio 1 dalies 1 ir 2 punktuose n […]
11. Bedarbių ir užimtų asmenų profesinis mokymas pagal šio straipsnio nuostatas pakartotinai gali būti organizuojamas ne anksčiau kaip po 3 metų baigus profesinio mokymo  […]
12. Užimtumo tarnybai privalo atlyginti:
1) bedarbis, be svarbių priežasčių nevykdantis šio straipsnio 1 ir 2 dalyse nurodytų sutarčių įsipareigojimų, išskyrus įsipareigojimą nenutraukti darbo sutarties ne trump […]
2) bedarbis, be svarbių priežasčių nevykdantis šio straipsnio 1 ir 2 dalyse nurodytų sutarčių įsipareigojimų nenutraukti darbo sutarties ne trumpiau negu 6 mėnesių laikot […]
3) užimtas asmuo, be svarbių priežasčių nevykdantis šio straipsnio 1 ir 2 dalyse nurodytų sutarčių įsipareigojimų, išskyrus įsipareigojimą nenutraukti darbo sutarties ne  […]
4) užimtas asmuo, be svarbių priežasčių nevykdantis šio straipsnio 1 ir 2 dalyse nurodytų sutarčių įsipareigojimo nenutraukti darbo sutarties ne trumpiau negu 6 mėnesių l […]
13. Užimtumo tarnybai jos patirtų šio straipsnio 14 dalyje nurodytų išlaidų neturi atlyginti be svarbių priežasčių nevykdantys šio straipsnio 1 ir 2 dalyse nurodytų sutar […]
14. Atlyginamos šios su profesiniu mokymu susijusios Užimtumo tarnybos patirtos išlaidos:
1) profesinio mokymo paslaugų;
2) mokymo stipendijos mokėjimo;
3) kelionės į profesinio mokymo vietą ir atgal;
4) apgyvendinimo;
5) privalomojo sveikatos tikrinimo ir skiepijimo nuo užkrečiamųjų ligų.
15. Šio straipsnio 14 dalyje nurodytos išlaidos, kurių šio straipsnio 1 ir 2 dalyse nurodytas sutartis sudariusios šalys sutartyse nustatytais terminais neatlygino Užimtu […]
16. Svarbiomis priežastimis, kurioms esant bedarbis neprivalo atlyginti Užimtumo tarnybai visų jos patirtų šio straipsnio 14 dalyje nurodytų išlaidų ir kai netaikomos šio įstatymo 22 straipsnio 6 dalies nuostatos, ir svarbiomis priežastimis, kurioms esant užimtas asmuo neprivalo atlyginti Užimtumo tarnybai visų jos patirtų šio straipsnio 14 dalies 1 punkte nurodytų išlaidų, o tuo atveju, kai užimtas asmuo profesinio mokymo metu buvo atleistas iš darbo, – taip pat jos patirtų šio straipsnio 14 dalies 2, 3 ir 4 punktuose nurodytų išlaidų, laikoma:
1) bedarbio ar užimto asmens liga, sužalojimas, nėštumas likus 70 kalendorinių dienų iki gimdymo, gimdymas ir 56 kalendorinės dienos po gimdymo (komplikuoto gimdymo atveju arba gimus dviem ir daugiau vaikų – 70 kalendorinių dienų po gimdymo), mirtis, Lietuvos Respublikos karo prievolės įstatyme nustatytų pareigų atlikimas, dėl Lietuvos Respublikos Vyriausybės paskelbtos ekstremaliosios situacijos ir karantino sustabdyta bedarbio profesinio mokymo teikėjo veikla;
2) darbo sutarties nutraukimas darbuotojo iniciatyva dėl svarbių priežasčių, darbdavio iniciatyva be darbuotojo kaltės, nesant darbo sutarties šalių valios, darbdavio bankroto atveju ir kai darbdavys pripažįsta, kad išbandymo rezultatai nepatenkinami;
3) darbo sutarties nutraukimas šios dalies 2 punkte nenurodytais pagrindais arba individualios veiklos nutraukimas, kai bedarbis ar užimtas asmuo per 15 darbo dienų nuo darbo sutarties arba individualios veiklos nutraukimo dienos pradeda dirbti pagal darbo sutartį arba vykdyti individualią veiklą pagal įgytą ar patobulintą kvalifikaciją. Bendra darbo pagal darbo sutartį ir (ar) individualios veiklos trukmė turi būti ne trumpesnė kaip 6 mėnesiai;
4) darbo sutarties nutraukimas, kai trišalėje sutartyje nurodytų įsipareigojimų vykdymas perleidžiamas trečiajam asmeniui, jeigu yra bedarbio ar užimto asmens, Užimtumo tarnybos, darbdavio ir trečiojo asmens rašytinis susitarimas.
17. Svarbiomis priežastimis, kurioms esant darbdavys neprivalo atlyginti Užimtumo tarnybai visų jos patirtų šio straipsnio 14 dalyje nurodytų išlaidų, laikoma:
1) darbo sutarties nutraukimas, kai darbdavys pripažįsta, kad išbandymo rezultatai nepatenkinami, arba darbuotojas nutraukia darbo sutartį per išbandymo laikotarpį, darbu […]
2) darbo sutarties nutraukimas šios dalies 1 punkte nenurodytais pagrindais, kai bedarbis ar užimtas asmuo per 15 darbo dienų nuo darbo sutarties nutraukimo dienos praded […]
3) darbo sutarties nutraukimas, kai trišalėje sutartyje nurodytų įsipareigojimų vykdymas perleidžiamas trečiajam asmeniui, jeigu yra bedarbio ar užimto asmens, Užimtumo t […]

OLDER EDITION (2022-04-01) of the citing provision (37 str. 16 d. 2 p.):
17. Svarbiomis priežastimis, kurioms esant darbdavys neprivalo atlyginti Užimtumo tarnybai visų jos patirtų šio straipsnio 14 dalyje nurodytų išlaidų, laikoma:
1) darbo sutarties nutraukimas, kai darbdavys pripažįsta, kad išbandymo rezultatai nepatenkinami, arba darbuotojas nutraukia darbo sutartį per išbandymo laikotarpį, darbuotojo iniciatyva dėl svarbių priežasčių arba be svarbių priežasčių, darbdavio iniciatyva dėl darbuotojo kaltės, nesant darbo sutarties šalių valios;
2) darbo sutarties nutraukimas šios dalies 1 punkte nenurodytais pagrindais, kai bedarbis ar užimtas asmuo per 15 darbo dienų nuo darbo sutarties nutraukimo dienos pradeda dirbti pagal darbo sutartį arba vykdyti individualią veiklą pagal įgytą ar patobulintą kvalifikaciją, o bendra darbo pagal darbo sutartį ir (ar) individualios veiklos trukmė yra ne trumpesnė kaip 6 mėnesiai;
3) darbo sutarties nutraukimas, kai trišalėje sutartyje nurodytų įsipareigojimų vykdymas perleidžiamas trečiajam asmeniui, jeigu yra bedarbio ar užimto asmens, Užimtumo tarnybos, darbdavio ir trečiojo asmens rašytinis susitarimas.

### 4af443382111
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 punkte“ veda į  užimtumo įstatymas 37 str. 16 d. 1 p., bet tekstas, kuris ten buvo 2022-04-01 redakcijoje, dabar yra 37 str. 15 d. 1 p.
Reference: „1 punkte“ at 37 str. 16 d. 2 p.

---

## Lietuvos bankas 2019-02-14 nutarimas Nr. 03-47: Dėl Kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą nei finansinės priemonės, depozitoriumo pro
Citing article, whole:
>>> 5/2010 (OL 2011 L 174, p. 1), su paskutiniais pakeitimais, padarytais 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyva 2014/65/ES dėl finansinių priemonių rinkų, kuria iš dalies keičiamos D

### x63eea3c4889
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2014-05-15, key: ['EU', 'direktyv', '2014/65'], issuer: su paskutiniais pakeitimais padarytais, dates: {'2014-05-14': 5, '2014-05-15': 3}

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
76 straipsnis. Biržos prekių išvestinių finansinių priemonių pozicijų ataskaitų teikimas pagal pozicijų turėtojų kategorijas
1. Finansų maklerio įmonė arba rinkos operatorius, administruojantys prekybos vietą, kurioje prekiaujama biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartinių taršos leidimų išvestinėmis finansinėmis priemonėmis, privalo:
1) kai prekybos vietose prekiaujama pasirinkimo sandoriais, viešai skelbti 2 savaitines ataskaitas, iš kurių viena neapimtų pasirinkimo sandorių, nurodydami skirtingų kategorijų asmenų turimas bendras atviras pozicijas, susijusias su skirtingomis biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartinių taršos leidimų išvestinėmis finansinėmis priemonėmis, kuriomis prekiaujama jų prekybos vietoje, taip pat nurodydami ilgųjų ir trumpųjų pozicijų skaičių pagal tokias kategorijas, jų pokyčius po ankstesnės ataskaitos paskelbimo dienos, kiekvienos kategorijos bendro atvirų pozicijų skaičiaus procentinę dalį ir kiekvienos kategorijos pozicijų turėtojų skaičių pagal šio straipsnio 6 dalį;
2) kai prekybos vietose neprekiaujama pasirinkimo sandoriais, viešai skelbti savaitinę ataskaitą, kurioje pateikiami šios dalies 1 punkte nustatyti duomenys;
3) šios dalies 1 ir 2 punktuose nurodytas ataskaitas pateikti priežiūros institucijai ir Europos vertybinių popierių ir rinkų institucijai;
4) priežiūros institucijai bent vieną kartą per dieną pateikti išsamią visų asmenų, įskaitant jų narius arba dalyvius ir jų klientus, turimų pozicijų išklotinę toje prekybos vietoje.
2. Pareigos, nurodytos šio straipsnio 1 dalies 1 ir 2 punktuose, taikomos tik tada, kai ir asmenų skaičius, ir jų atvirosios biržos prekių išvestinių finansinių priemonių pozicijos viršija teisės aktuose nustatytas minimalias ribas. Pozicijų išklotinės teikimo reikalavimas netaikomas kitiems vertybiniams popieriams, kurie nurodyti šio įstatymo 3 straipsnio 52 dalies 3 punkte ir yra susiję su biržos preke arba šio įstatymo 3 straipsnio 15 dalies 10 punkte nurodyta finansine priemone.
>>> 3. Ataskaitose, nurodytose šio straipsnio 1 dalies 1 ir 2 punktuose, ir išklotinėse, nurodytose šio straipsnio [[1 dalies 3 punkte]], biržos prekių išvestinių finansinių priemonių ir apyvartinių taršos leidimų išvestinių finansinių priemonių pozicijos skirstomos į:
1) pozicijas, kuriomis objektyviai įvertinus mažinama tiesiogiai su komercine veikla susijusi rizika;
2) kitas pozicijas.
4. Finansų maklerio įmonės, prekiaujančios biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartinių taršos leidimų išvestinėmis finansinėmis priemonėmis ne prekybos vietoje, šio įstatymo 72 straipsnio 10 dalyje nurodytai centrinei priežiūros institucijai arba, kai centrinės priežiūros institucijos nėra, priežiūros institucijai, kai ji prižiūri prekybos vietą, kurioje prekiaujama tomis biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartinių taršos leidimų išvestinėmis finansinėmis priemonėmis, arba centrinei priežiūros institucijai, jeigu tomis biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartinių taršos leidimų išvestinėmis finansinėmis priemonėmis dideliu mastu prekiaujama prekybos vietose, esančiose ne vienoje valstybėje narėje, kasdien privalo pateikti:
1) išsamią pozicijų išklotinę, nurodydamos pozicijas, įgytas sudarant ekonomiškai lygiavertes nebiržinės prekybos sutartis;
2) duomenis apie savo klientus ir tų klientų klientus, kol pasiekiamas galutinis klientas, kaip nurodyta Reglamento (ES) Nr. 600/2014 26 straipsnyje ir Reglamento (ES) Nr. 1227/2011 8 straipsnyje, kai tai susiję su didmeniniais energetikos produktais.
5. Kad būtų užtikrintas šio įstatymo 72 straipsnio 1 dalies nuostatų įgyvendinimas, reguliuojamos rinkos nariai ar dalyviai, daugiašalės prekybos sistemos ir organizuotos prekybos sistemos klientai finansų maklerio įmonei arba rinkos operatoriui, administruojantiems prekybos vietą, bent vieną kartą per dieną privalo pateikti išsamią informaciją apie savo biržos prekių išvestinių finansinių priemonių pozicijas, turimas pagal sandorius, kuriais prekiaujama toje prekybos vietoje, taip pat apie savo klientų turimas biržos prekių išvestinių finansinių priemonių pozicijas ir tų klientų pozicijas, kol pasiekiamas galutinis klientas.
6. Asmenis, turinčius biržos prekių išvestinių finansinių priemonių arba apyvartinių taršos leidimų išvestinių finansinių priemonių pozicijų, finansų maklerio įmonė arba rinkos operatorius, administruojantys tą prekybos vietą, atsižvelgdami į kiekvieną taikomą veiklos leidimą, pagal pagrindinės veiklos pobūdį priskiria prie vienos iš šių kategorijų:
1) finansų maklerio įmonių arba kredito įstaigų;
2) kolektyvinio investavimo subjektų arba profesionaliesiems investuotojams skirtų kolektyvinio investavimo subjektų valdymo įmonių;
3) kitų finansų įstaigų, įskaitant draudimo įmones ir perdraudimo įmones, taip pat subjektus, vykdančius profesinių pensijų kaupimo veiklą;
4) komercinių įmonių;
5) kai turima apyvartinių taršos leidimų išvestinių finansinių priemonių, – prie veiklos vykdytojų, veikiančių pagal Lietuvos Respublikos klimato kaitos valdymo įstatymą.
5 skyrius. Neteko galios nuo 2022-01-02
Skyriaus naikinimas:
VI SKYRIUS
FINANSINIŲ PRIEMONIŲ APSKAITA

Cited place: in the same article, shown above.

OLDER EDITION (2025-07-01) of the cited article:
76 straipsnis. Biržos prekių išvestinių finansinių priemonių pozicijų ataskaitų teikimas pagal pozicijų turėtojų kategorijas
1. Finansų maklerio įmonė arba rinkos operatorius, administruojantys prekybos vietą, kurioje prekiaujama biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartiniais taršos leidimais ar su apyvartiniais taršos leidimais susietomis išvestinėmis finansinėmis priemonėmis, privalo:
1) kas savaitę viešai skelbti ataskaitą, kurioje nurodomos agreguotos pozicijos, tenkančios skirtingų kategorijų asmenims, jų prekybos vietoje prekiaujantiems įvairiomis biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartiniais taršos leidimais ar su apyvartiniais taršos leidimais susietomis išvestinėmis finansinėmis priemonėmis, taip pat nurodomas ilgųjų ir trumpųjų pozicijų skaičius pagal pozicijų turėtojų kategorijas, jų pokyčius po ankstesnės ataskaitos, kiekvienos pozicijų turėtojų kategorijos bendro atvirųjų pozicijų skaičiaus procentinė dalis ir kiekvienos kategorijos pozicijų turėtojų skaičius pagal kategorijas, nustatytas šio straipsnio 6 dalyje;
2) šios dalies 1 punkte nurodytą ataskaitą pateikti priežiūros institucijai ir Europos vertybinių popierių ir rinkų institucijai;
3) priežiūros institucijai bent vieną kartą per dieną pateikti išsamią visų asmenų, įskaitant jų narius arba dalyvius ir jų klientus, turimų pozicijų išklotinę toje prekybos vietoje.
2. Pareigos, nurodytos šio straipsnio 1 dalies 1 ir 2 punktuose, taikomos tik tada, kai ir asmenų skaičius, ir jų atvirosios biržos prekių išvestinių finansinių priemonių […]
3. Ataskaitose, nurodytose šio straipsnio 1 dalies 1 punkte, ir išklotinėse, nurodytose šio straipsnio 1 dalies 3 punkte, biržos prekių išvestinių finansinių priemonių po […]
1) pozicijas, kuriomis objektyviai įvertinus mažinama tiesiogiai su komercine veikla susijusi rizika;
2) kitas pozicijas.
4. Finansų maklerio įmonės, prekiaujančios biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartiniais taršos leidimais ar su apyvartiniais taršos leidimais su […]
1) išsamią pozicijų išklotinę, nurodydamos pozicijas, įgytas prekiaujant biržos prekių išvestinėmis finansinėmis priemonėmis arba apyvartiniais taršos leidimais ar su apy […]
2) duomenis apie savo klientus ir tų klientų klientus, kol bus pasiektas galutinis klientas, kaip nurodyta Reglamento (ES) Nr. 600/2014 26 straipsnyje, ir Reglamento (ES) […]
5. Kad būtų užtikrintas šio įstatymo 72 straipsnio 1 dalies nuostatų įgyvendinimas, reguliuojamos rinkos nariai ar dalyviai, daugiašalės prekybos sistemos ir organizuotos […]
6. Asmenis, turinčius biržos prekių išvestinių finansinių priemonių arba apyvartinių taršos leidimų ar su apyvartiniais taršos leidimais susietų išvestinių finansinių pri […]
1) finansų maklerio įmonių arba kredito įstaigų;
2) kolektyvinio investavimo subjektų arba profesionaliesiems investuotojams skirtų kolektyvinio investavimo subjektų valdymo įmonių;
3) kitų finansų įstaigų, įskaitant draudimo įmones ir perdraudimo įmones, taip pat subjektus, vykdančius profesinių pensijų kaupimo veiklą;
4) komercinių įmonių;
5) kai turima apyvartinių taršos leidimų ar su apyvartiniais taršos leidimais susietų išvestinių finansinių priemonių, – prie veiklos vykdytojų, veikiančių pagal Klimato  […]
5 skyrius. Neteko galios nuo 2022-01-02
Skyriaus naikinimas:
VI SKYRIUS
FINANSINIŲ PRIEMONIŲ APSKAITA

OLDER EDITION (2025-07-01) of the citing provision (76 str. 3 d.):
3. Ataskaitose, nurodytose šio straipsnio 1 dalies 1 punkte, ir išklotinėse, nurodytose šio straipsnio 1 dalies 3 punkte, biržos prekių išvestinių finansinių priemonių pozicijos skirstomos į:
1) pozicijas, kuriomis objektyviai įvertinus mažinama tiesiogiai su komercine veikla susijusi rizika;
2) kitas pozicijas.

### 08281c6a3088
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalies 3 punkte“ veda į  finansinių priemonių rinkų įstatymas 76 str. 1 d. 3 p., bet tekstas, kuris ten buvo 2025-07-01 redakcijoje, dabar yra 76 str. 1 d. 4 p.
Reference: „1 dalies 3 punkte“ at 76 str. 3 d.

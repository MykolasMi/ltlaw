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

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Ūkinės veiklos, galinčios daryti poveikį aplinkai, planavimas ir leidimų išdavimas
¶1 Planuojant vykdyti ūkinę veiklą, kuriai reikia atlikti Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nustatytas procedūras, negali būti priimami iš anks […]
¶2 Valstybės institucijos ir savivaldybės meras ar jo įgaliotas savivaldybės administracijos direktorius, Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nus […]
¶3 Ūkinei veiklai, kuriai turi būti atliktos Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nustatytos procedūros, įstatymuose įtvirtinti leidimai (statybą leidžiantis dokumentas, leidimas naudoti žemės gelmių išteklius arba ertmes, taršos integruotos prevencijos ir kontrolės leidimas, taršos leidimas ir kiti šiame ar kituose įstatymuose nurodyti leidimai) išduodami ar keičiami arba įrenginiai įregistruojami ar jų registracijos duomenys tikslinami turint galiojantį atsakingosios institucijos sprendimą dėl planuojamos ūkinės veiklos poveikio aplinkai, pagal kurį planuojama ūkinė veikla atitinka teisės aktų reikalavimus ir nedarys reikšmingo neigiamo poveikio aplinkai (toliau šiame straipsnyje – sprendimas dėl poveikio aplinkai), ar atrankos dėl poveikio aplinkai vertinimo išvadą, kad poveikio aplinkai vertinimas neprivalomas (toliau šiame straipsnyje – atrankos išvada), išskyrus atvejus, kai taršos integruotos prevencijos ir kontrolės leidimas ar taršos leidimas keičiamas arba įrenginio registracijos duomenys tikslinami dėl priežasčių, nesusijusių su eksploatuojamo įrenginio pobūdžio ar veikimo pakeitimu arba išplėtimu, galinčiu daryti reikšmingą neigiamą poveikį žmonių sveikatai arba aplinkai, kaip nustatyta Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme. Jeigu planuojamai ūkinei veiklai, kuriai turi būti atliktos Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nustatytos procedūros, vykdyti nereikia šiame ar kituose įstatymuose įtvirtintų leidimų, ūkinę veiklą galima pradėti tik gavus sprendimą dėl poveikio aplinkai ar atrankos išvadą.
>>> ¶4 Jeigu fizinis asmuo, juridinis asmuo ar jo padalinys (įskaitant užsienio valstybės juridinį asmenį ar kitą organizaciją, taip pat jų padalinį) (toliau šiame straipsnyje, šio įstatymo 15^1, 19, 19^1, 19^2 ir 19^3 straipsniuose – fizinis ar juridinis asmuo) turi galiojantį statybą leidžiantį dokumentą ar leidimą naudoti žemės gelmių išteklius arba ertmes, išduotą galiojant sprendimui dėl poveikio aplinkai arba atrankos išvadai, išduodant taršos integruotos prevencijos ir kontrolės leidimą, taršos leidimą ar kitą leidimą, pagal kurį bus vykdoma sprendime dėl poveikio aplinkai ar atrankos išvadoje įrašyta ūkinė veikla, arba įregistruojant įrenginį šio straipsnio [[trečiosios dalies]] nuostatos netaikomos.
>>> ¶5 Šio straipsnio [[trečiojoje dalyje]] nurodytų leidimų turinys ir ūkinės veiklos vykdymo ir (ar) ūkinės veiklos užbaigimo sąlygos, jeigu jos nustatomos leidimuose, turi atitikti sprendime dėl poveikio aplinkai nustatytas planuojamos ūkinės veiklos įgyvendinimo sąlygas, nurodytą ūkinės veiklos mastą, fizines ir technines charakteristikas ir nustatytas priemones reikšmingam neigiamam poveikiui aplinkai išvengti, sumažinti, kompensuoti ir (ar) atkurti tai, kas pažeista, arba atrankos išvadoje nurodytą ūkinės veiklos mastą, fizines ir technines charakteristikas ir nustatytas priemones reikšmingam neigiamam poveikiui aplinkai išvengti ir (ar) užkirsti jam kelią.
>>> ¶6 Šio straipsnio [[trečiojoje dalyje]] nurodytuose leidimuose ar prie įrenginio registracijos duomenų pateikiama nuoroda į atsakingosios institucijos paviešintą sprendimą dėl poveikio aplinkai, kuriuo remiantis išduotas ar pakeistas leidimas arba įregistruotas įrenginys.
¶7 Planuojantis, vykdantis ar užbaigiantis ūkinę veiklą fizinis ar juridinis asmuo privalo užtikrinti, kad pasirengimo vykdyti planuojamą ūkinę veiklą ir (ar) ūkinės veiklos […]
>>> ¶8 Fizinis ar juridinis asmuo, rengiantis Lietuvos Respublikos statybos įstatyme nurodytus statinių, kuriuose planuojama vykdyti ūkinę veiklą, galinčią daryti poveikį aplinkai, projektus, projektiniuose pasiūlymuose ir statinio projekte privalo numatyti priemones gamtos ištekliams racionaliai naudoti, suprojektuoti priemones reikšmingam neigiamam poveikiui aplinkai išvengti, užkirsti jam kelią, sumažinti, kompensuoti ir (ar) atkurti tai, kas pažeista, vadovaudamasis šio straipsnio [[trečiojoje dalyje]] nurodytu sprendimu dėl poveikio aplinkai ar atrankos išvada.
¶9 Statybos įstatyme nurodytos valstybės institucijos, nagrinėjusios poveikio aplinkai vertinimo dokumentus ar atrankos informaciją, ir savivaldybės administracija, tikrinda […]
1) nepasibaigęs sprendimo dėl poveikio aplinkai arba atrankos išvados galiojimo terminas;
2) projektiniai pasiūlymai atitinka sprendime dėl poveikio aplinkai arba atrankos išvadoje įrašytos ūkinės veiklos mastą, fizines ir technines charakteristikas;
3) projektiniai pasiūlymai atitinka aplinkos apsaugą reglamentuojančių teisės aktų reikalavimus.
>>> ¶10 Valstybės ir savivaldybės institucija ir įstaiga, planuojamai ūkinei veiklai, kuriai atliktas poveikio aplinkai vertinimas, išdavusi ar pakeitusi šio straipsnio [[trečiojoje dalyje]] nurodytą leidimą ar priėmusi sprendimą atsisakyti jį išduoti (įskaitant įrenginių registraciją) arba įregistravusi įrenginį ar patikslinusi jo registracijos duomenis, teisės aktų, reglamentuojančių šių leidimų išdavimą ir (ar) pakeitimą, nustatyta tvarka, bet ne vėliau kaip per 5 darbo dienas, apie tai informuoja visuomenę, atsakingąją instituciją, sprendime dėl poveikio aplinkai nurodytus poveikio aplinkai vertinimo subjektus, jeigu atliktas planuojamos ūkinės veiklos tarpvalstybinio poveikio aplinkai vertinimas, – ir Vyriausybės įgaliotą aplinkos apsaugos instituciją, koordinuojančią tarpvalstybinio poveikio aplinkai vertinimo procesą, pateikdama nuorodą į paskelbtą leidimą ar jo pakeitimą, ar sprendimą atsisakyti išduoti leidimą (įskaitant įrenginių registraciją) arba įrenginio registracijos duomenis.
>>> ¶11 Vyriausybės įgaliota aplinkos apsaugos institucija, koordinuojanti tarpvalstybinio poveikio aplinkai vertinimo procesą, gavusi šio straipsnio [[dešimtojoje dalyje]] nurodytą informaciją, aplinkos ministro nustatyta tvarka informuoja apie išduotą leidimą ar jo pakeitimą, ar priimtą sprendimą atsisakyti jį išduoti (įskaitant įrenginių registraciją) arba įrenginio registraciją ar jo registracijos duomenų patikslinimą tarpvalstybinio poveikio aplinkai vertinimo procedūrose dalyvavusią Europos Sąjungos valstybę narę ir (ar) užsienio valstybę, ne Europos Sąjungos valstybę narę, prisijungusią prie Jungtinių Tautų Organizacijos 1991 m. Konvencijos dėl poveikio aplinkai vertinimo tarpvalstybiniame kontekste (toliau – Espo konvencija).
¶12 Jeigu tarpvalstybinio poveikio aplinkai vertinimo metu, vadovaujantis Espo konvencijos 7 straipsnio 1 dalimi, su tarpvalstybinio poveikio aplinkai vertinimo procedūrose d […]
13. Neteko galios nuo 2025-11-01
14. Neteko galios nuo 2025-11-01

Cited place: in the same article, shown above.

### 46ff8dee6d2e
Tool says: the cited place does not exist in the same law.
Details: „trečiojoje dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 3 d.
Reference: „trečiojoje dalyje“ at 15 str. 10 d.

### 9bba1d4a2865
Tool says: the cited place does not exist in the same law.
Details: „dešimtojoje dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 10 d.
Reference: „dešimtojoje dalyje“ at 15 str. 11 d.

### 863e8e7edc4a
Tool says: the cited place does not exist in the same law.
Details: „trečiosios dalies“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 3 d.
Reference: „trečiosios dalies“ at 15 str. 4 d.

### 606be64dfba6
Tool says: the cited place does not exist in the same law.
Details: „trečiojoje dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 3 d.
Reference: „trečiojoje dalyje“ at 15 str. 5 d.

### 43cf643eea04
Tool says: the cited place does not exist in the same law.
Details: „trečiojoje dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 3 d.
Reference: „trečiojoje dalyje“ at 15 str. 6 d.

### 56a2ade35977
Tool says: the cited place does not exist in the same law.
Details: „trečiojoje dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 3 d.
Reference: „trečiojoje dalyje“ at 15 str. 8 d.

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, whole:
210 straipsnis. Kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkų, teikiančių paslaugas ar įsisteigusių Lietuvos Respublikoje, priežiūra
1. Kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkų, teikiančių paslaugas Lietuvos Respublikoje, ar šių tarpininkų Lietuvos Respublikoje įsteigtų filialų veiklos priežiūrą atlieka šios Europos ekonominės erdvės valstybės priežiūros institucija. Nepaisant šios nuostatos, priežiūros institucija prižiūri, kaip laikomasi draudėjų informavimo ir kitų veiklos Lietuvos Respublikoje vykdymo reikalavimų, ir turi kitas šiame straipsnyje nustatytas teises ir pareigas.
2. Priežiūros institucija turi teisę:
1) gauti informaciją iš kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko ar jo įsteigto filialo;
2) atlikti kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko filialo patikrinimus šio įstatymo 212 straipsnyje nustatyta tvarka;
3) dalyvauti kitos Europos ekonominės erdvės valstybės priežiūros institucijai atliekant šios Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko filialo patikrinimą;
>>> 4) šio įstatymo 205 straipsnio 1 dalies 13 ir 20 punktuose nustatytais pagrindais, taip pat kai pablogėja kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko įmonės filialo finansinė būklė ir ji nebeatitinka teisės aktuose nustatytų reikalavimų, kai pažeisti draudėjų, apdraustųjų, naudos gavėjų ar nukentėjusių trečiųjų asmenų interesai arba kyla tokio pablogėjimo ar pažeidimo grėsmė ar kai kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko ar jo filialo rizikinga veikla gali pakenkti draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams, taikyti poveikio priemones, numatytas šio straipsnio [[3 dalyje]];
5) teikti rekomendacijas ir privalomus nurodymus kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkui ar jo įsteigtam filialui dėl jų veiklos Lietuvos Respublikoje.
3. Priežiūros institucija turi teisę taikyti šias poveikio priemones kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkui ar jo filialui:
1) įspėti kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininką dėl šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimų ir nurodyti per nustatytą terminą nutraukti teisės akto pažeidimą bei užtikrinti, kad jis nesikartotų;
2) reikalauti pakeisti kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko įmonės filialo Lietuvos Respublikoje vadovą ar darbuotojus, vykdančius draudimo ar perdraudimo produktų platinimo veiklą;
3) skirti šiame įstatyme nustatytas baudas;
4) laikinai ar visam laikui uždrausti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo produktų platinimo veiklą Lietuvos Respublikoje.
4. Priežiūros institucija privalo informuoti kitos Europos ekonominės erdvės valstybės priežiūros instituciją, kai yra pagrindas manyti, kad kitų Europos ekonominės erdvės valstybių draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkas, teikiantis paslaugas ar įsteigęs filialą Lietuvos Respublikoje, pažeidžia jam taikomų Lietuvos Respublikos teisės aktų reikalavimus, kad ši imtųsi visų teisės aktų leidžiamų priemonių pažeidimams pašalinti.
5. Jeigu paaiškėja, kad šio straipsnio 4 dalyje numatytos priemonės nėra pakankamos arba jų nebuvo imtasi ir draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkas toliau vykdo veiklą, galinčią pakenkti draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams ar tinkamam draudimo ar perdraudimo produktų rinkų veikimui, priežiūros institucija, prieš tai įspėjusi kitos Europos ekonominės erdvės valstybės priežiūros instituciją, turi teisę taikyti poveikio priemones, numatytas šio straipsnio 3 dalies 2, 3 ir 4 punktuose. Kai neatidėliotinai būtina (yra tiesioginė grėsmė draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams ar tinkamam draudimo ar perdraudimo produktų rinkų veikimui), priežiūros institucija šias poveikio priemones taiko neatsižvelgdama į šio straipsnio 4 dalies nuostatas. Priežiūros institucija gali kreiptis į Europos draudimo ir profesinių pensijų instituciją pagalbos pagal Reglamento (ES) Nr. 1094/2010 19 straipsnį.
6. Priežiūros institucija parenka poveikio priemonę atsižvelgdama į pažeidimo, dėl kurio taikoma ši priemonė, turinį, šio pažeidimo ir taikomos priemonės pasekmes kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkui ar jo filialui. Apie taikomą poveikio priemonę nedelsiant pranešama kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininkui, kitos Europos ekonominės erdvės valstybės priežiūros institucijai, Europos draudimo ir profesinių pensijų institucijai ir Komisijai.
7. Jeigu kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko pagrindinė veiklos vieta, iš kurios vadovaujama pagrindinei veiklai, yra Lietuvos Respublikoje, priežiūros institucija gali susitarti su buveinės valstybės priežiūros institucija, kad priežiūros institucija vykdytų kitos Europos ekonominės erdvės valstybės draudimo, perdraudimo ar papildomos draudimo veiklos tarpininko veiklos priežiūrą.
8. Priežiūros institucija, informavusi buveinės valstybės priežiūros instituciją, gali taikyti visas būtinas šiame įstatyme numatytas priemones, siekdama apsaugoti draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų teises, kai kitos Europos ekonominės erdvės valstybės draudimo produktų platintojo veikla yra visiškai ar daugiausia susijusi su Lietuvos Respublikos teritorija ir jis Lietuvos Respublikoje vykdo veiklą naudodamasis laisve teikti paslaugas arba įsisteigimo laisve tik siekdamas išvengti teisės aktų nuostatų, kurios būtų taikomos, jei draudimo produktų platintojo gyvenamoji vieta ar registruota buveinė būtų Lietuvos Respublikoje, taikymo ir kai jo veikla galėtų pažeisti vartotojų teises Lietuvos Respublikoje. Priežiūros institucija dėl šio klausimo taip pat gali kreiptis į Europos draudimo ir profesinių pensijų instituciją pagalbos pagal Reglamento (ES) Nr. 1094/2010 19 straipsnį.

Cited place: in the same article, shown above.

OLDER EDITION (2018-06-15) of the cited article:
210 straipsnis. Kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininkų, teikiančių paslaugas ar įsisteigusių Lietuvos Respublikoje, priežiūra
1. Kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininkų, teikiančių paslaugas Lietuvos Respublikoje, ar šių tarpininkų Lietuvos Respublikoje įsteigtų filialų veiklos priežiūrą atlieka šios valstybės priežiūros institucija. Nepaisant šios nuostatos, priežiūros institucija turi teisę prižiūrėti, ar šie subjektai, vykdydami veiklą Lietuvos Respublikoje, laikosi šiame įstatyme tiesiogiai jiems nustatytų reikalavimų ir kitų Lietuvos Respublikos teisės aktų, ir turi kitas šiame straipsnyje nustatytas teises ir pareigas.
2. Priežiūros institucija turi teisę:
1) gauti informaciją iš kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko ar jo įsteigto filialo;
2) atlikti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko filialo patikrinimus šio įstatymo 212 straipsnyje nustatyta tvarka;
3) dalyvauti kitos Europos ekonominės erdvės valstybės priežiūros institucijos atliekamame šios Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko filialo patikrinime;
4) šio įstatymo 205 straipsnio 1 dalies 1 ir 2 punktuose nustatytais pagrindais, taip pat kai pablogėja kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko įmonės filialo finansinė būklė ir ji nebeatitinka teisės aktuose nustatytų reikalavimų, kai pažeisti draudėjų, apdraustųjų, naudos gavėjų ar nukentėjusių trečiųjų asmenų interesai arba kyla tokio pablogėjimo ar pažeidimo grėsmė ar kai kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko ar jo filialo rizikinga veikla gali pakenkti draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams, taikyti poveikio priemones, numatytas šio straipsnio 3 dalyje;
5) teikti rekomendacijas ir privalomus nurodymus Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininkui ar jo įsteigtam filialui dėl jų veiklos Lietuvos Respublikoje.
3. Kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininkui priežiūros institucija turi teisę taikyti šias poveikio priemones:
1) įspėti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininką dėl nustatytų Lietuvos Respublikos teisės aktų pažeidimų ir nustatyti šių pažeidimų pašalinimo terminus;
2) neteko galios nuo 2017-01-01;
3) reikalauti pakeisti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko įmonės filialo Lietuvos Respublikoje vadovą ar darbuotojus, vykdančius tarpininkavimo veiklą;
4) skirti Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko įmonei baudą (šio įstatymo 208 straipsnis);
5) laikinai ar visam laikui uždrausti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko veiklą Lietuvos Respublikoje.
4. Priežiūros institucija parenka poveikio priemonę atsižvelgdama į pažeidimo, dėl kurio taikoma ši priemonė, turinį, šio pažeidimo ir taikomos priemonės pasekmes kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininkui ar jo filialui. Apie taikomą poveikio priemonę nedelsiant pranešama kitos Europos ekonominės erdvės valstybės priežiūros institucijai.

Cited law (where the old text stands now), 209 straipsnis today:
209 straipsnis. Kitų Europos ekonominės erdvės valstybių draudimo ar perdraudimo įmonių, teikiančių paslaugas ar įsisteigusių Lietuvos Respublikoje, priežiūra
1. Kitų Europos ekonominės erdvės valstybių draudimo ar perdraudimo įmonių, teikiančių paslaugas Lietuvos Respublikoje, ar šių įmonių Lietuvos Respublikoje įsteigtų filialų finansinę priežiūrą atlieka atitinkamų Europos ekonominės erdvės valstybių priežiūros institucijos. Nepaisant šios nuostatos, priežiūros institucija turi teisę prižiūrėti, ar šie subjektai, vykdydami veiklą Lietuvos Respublikoje, nepažeidžia viešosios tvarkos sąlygų (šio įstatymo 74 straipsnio 1 dalis) ir turi kitas šiame straipsnyje nustatytas teises ir pareigas.
2. Priežiūros institucija privalo informuoti kitos Europos ekonominės erdvės valstybės priežiūros instituciją, kai yra pagrindas manyti, kad kitų Europos ekonominės erdvės valstybių draudimo ar perdraudimo įmonių, teikiančių paslaugas Lietuvos Respublikoje, ir Europos ekonominės erdvės valstybių draudimo ar perdraudimo įmonių filialų, įsteigtų Lietuvos Respublikoje, veikla galėtų turėti įtakos tos įmonės stabiliai ir patikimai finansinei būklei.
3. Priežiūros institucija:
1) turi teisę iš kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonės ar jos filialo gauti informaciją, reikalingą priežiūros funkcijoms atlikti. Informacija pateikiama lietuvių ir (ar) anglų kalbomis;
2) turi teisę atlikti Lietuvos Respublikoje įsteigto filialo patikrinimus šio įstatymo 212 straipsnyje nustatyta tvarka;
3) turi teisę dalyvauti kitos Europos ekonominės erdvės valstybės priežiūros institucijos atliekamame Europos ekonominės erdvės valstybės draudimo ir perdraudimo įmonės filialo Lietuvos Respublikoje patikrinime;
4) turi teisę šio įstatymo 205 straipsnio 1 dalies 13 ir 20 punktuose nustatytais pagrindais, taip pat kai pablogėja kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonės finansinė būklė, kai kitos Europos ekonominės erdvės valstybės draudimo įmonės veikla gali pažeisti draudėjų, apdraustųjų, naudos gavėjų ar nukentėjusių trečiųjų asmenų interesus arba kyla tokio pablogėjimo ar pažeidimo grėsmė, taikyti poveikio priemones, nustatytas šio straipsnio 4 dalyje;
5) gavusi prašymą iš kitos Europos ekonominės erdvės valstybės priežiūros institucijos, neatsižvelgdama į kitas šio straipsnio nuostatas, privalo taikyti poveikio priemones, nurodytas šio straipsnio 4 dalies 3 ir 5 punktuose;
6) turi teisę teikti rekomendacijas ir privalomus nurodymus kitos Europos ekonominės erdvės valstybės draudimo ir perdraudimo įmonei ar jos filialui dėl jų veiklos Lietuvos Respublikoje.
4. Kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonei priežiūros institucija turi teisę taikyti šias poveikio priemones:
1) įspėti dėl šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimų ir nurodyti per nustatytą terminą nutraukti teisės akto pažeidimą bei užtikrinti, kad jis nesikartotų;
2) reikalauti, kad būtų pakeistas kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonės filialo vadovas;
3) šio įstatymo 207 straipsnio 2 dalyje nustatyta tvarka ir kai yra kitos Europos ekonominės erdvės valstybės priežiūros institucijos prašymas, areštuoti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonės turtą, esantį Lietuvos Respublikoje;
4) skirti šiame įstatyme nustatytas baudas;
5) laikinai ar visam laikui uždrausti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonei vykdyti veiklą Lietuvos Respublikoje.
5. Kai kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonė pažeidžia jai taikomus Lietuvos Respublikos teisės aktus, nepateikia informacijos priežiūros institucijai arba kitos Europos ekonominės erdvės valstybės draudimo įmonė vykdo rizikingą veiklą, galinčią pakenkti draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams, priežiūros institucija pirmiausia skiria šio straipsnio 4 dalies 1 punkte nustatytą poveikio priemonę. Jeigu pažeidimai nepašalinami priežiūros institucijos nustatytais terminais ir tvarka, priežiūros institucija privalo apie tai pranešti kitos Europos ekonominės erdvės valstybės priežiūros institucijai ir prašyti, kad ši imtųsi visų teisės aktų leidžiamų priemonių pažeidimams pašalinti.
6. Jeigu paaiškėja, kad šio straipsnio 5 dalyje numatytos priemonės nėra pakankamos pažeidimams pašalinti, priežiūros institucija, prieš tai įspėjusi kitos Europos ekonominės erdvės valstybės priežiūros instituciją, turi teisę taikyti poveikio priemones, numatytas šio straipsnio 4 dalies 2, 4 ir 5 punktuose. Kai neatidėliotinai būtina (yra tiesioginė grėsmė draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams ar tinkamam draudimo ar perdraudimo produktų rinkų veikimui), priežiūros institucija taiko šias poveikio priemones neatsižvelgdama į šio straipsnio 5 dalies nuostatas. Priežiūros institucija gali kreiptis į Europos draudimo ir profesinių pensijų instituciją pagalbos pagal Reglamento (ES) Nr. 1094/2010 19 straipsnį.
7. Poveikio priemonė parenkama atsižvelgiant į pažeidimo, dėl kurio ji taikoma, turinį, šio pažeidimo ir taikomos priemonės pasekmes kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonei ir Lietuvos Respublikos draudimo sistemos saugumui, stabilumui ir patikimumui. Apie taikomą poveikio priemonę priežiūros institucija raštu praneša kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo įmonei ir išsamiai nurodo šios priemonės taikymo motyvus.

OLDER EDITION (2018-06-15) of the citing provision (210 str. 2 d. 4 p.):
2. Priežiūros institucija turi teisę:
1) gauti informaciją iš kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko ar jo įsteigto filialo;
2) atlikti kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko filialo patikrinimus šio įstatymo 212 straipsnyje nustatyta tvarka;
3) dalyvauti kitos Europos ekonominės erdvės valstybės priežiūros institucijos atliekamame šios Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko filialo patikrinime;
4) šio įstatymo 205 straipsnio 1 dalies 1 ir 2 punktuose nustatytais pagrindais, taip pat kai pablogėja kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko įmonės filialo finansinė būklė ir ji nebeatitinka teisės aktuose nustatytų reikalavimų, kai pažeisti draudėjų, apdraustųjų, naudos gavėjų ar nukentėjusių trečiųjų asmenų interesai arba kyla tokio pablogėjimo ar pažeidimo grėsmė ar kai kitos Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininko ar jo filialo rizikinga veikla gali pakenkti draudėjų, apdraustųjų, nukentėjusių trečiųjų asmenų ir naudos gavėjų interesams, taikyti poveikio priemones, numatytas šio straipsnio 3 dalyje;
5) teikti rekomendacijas ir privalomus nurodymus Europos ekonominės erdvės valstybės draudimo ar perdraudimo tarpininkui ar jo įsteigtam filialui dėl jų veiklos Lietuvos Respublikoje.

### d2e6c70f5ad0
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalyje“ veda į  draudimo įstatymas 210 str. 3 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 209 str. 4 d.
Reference: „3 dalyje“ at 210 str. 2 d. 4 p.

---

## Lietuvos Respublikos indėlių ir įsipareigojimų investuotojams draudimo įstatymas
Citing article, whole:
35 straipsnis. Pertvarkymo fondo administravimo finansavimas
>>> 1. Pertvarkymo fondo administravimas finansuojamas iš Pertvarkymo fondo dalyvių mokamų administravimo įmokų. Kiti Lietuvos Respublikos finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodyti subjektai moka įmokas Bendros pertvarkymo valdybos administracinėms išlaidoms finansuoti Reglamento (ES) Nr. 806/2014 ir Reglamento (ES) Nr. 2017/2361 nustatyta tvarka. Lietuvos banko ir (arba) Bendros pertvarkymo valdybos pateiktus prašymus patikrinti Bendros pertvarkymo valdybos sprendimų dėl Lietuvos Respublikoje licencijuoto finansų sektoriaus subjekto atskirų mokėtinų sumų (toliau – Bendros pertvarkymo valdybos sprendimas) autentiškumą nagrinėja Lietuvos apeliacinis teismas mutatis mutandis taikydamas Lietuvos Respublikos civilinį procesą reglamentuojančių Europos Sąjungos ir tarptautinės teisės aktų įgyvendinimo įstatymo 4 straipsnio 4, 5 ir 6 dalių nuostatas tiek, kiek šioje dalyje nenustatyta kitaip. Lietuvos apeliacinis teismas patikrina Bendros pertvarkymo valdybos sprendimo autentiškumą ne vėliau kaip per 20 darbo dienų nuo prašymo gavimo teisme dienos. Lietuvos apeliacinio teismo nutartis, kuria išsprendžiamas Bendros pertvarkymo valdybos sprendimo autentiškumo klausimas, kasacine tvarka neskundžiama. Bendros pertvarkymo valdybos sprendimas ir įsiteisėjusi Lietuvos apeliacinio teismo nutartis, kuria išspręstas Bendros pertvarkymo valdybos sprendimo autentiškumo klausimas, yra vykdomieji dokumentai.
2. Pertvarkymo fondo dalyvio administravimo įmokos metinė norma yra ne didesnė kaip 0,1 procento nuo jo metinės įmokos sumos, mokamos į Pertvarkymo fondą pagal šio įstatymo 33 straipsnį, bet visais atvejais mokėtina įmokos suma yra ne mažesnė kaip 1 000 eurų.
3. Tam tikrų metų administravimo įmokų dydžius nustato draudimo įmonės savininko teises ir pareigas įgyvendinanti institucija. Nustatant įmokų dydį, atsižvelgiama į draudimo įmonės atliekamas funkcijas ir patiriamas išlaidas, susijusias su Pertvarkymo fondo administravimu. Draudimo įmonė, pasikonsultavusi su Pertvarkymo fondo dalyviais, pateikia draudimo įmonės savininko teises ir pareigas įgyvendinančiai institucijai pagrįstus pasiūlymus dėl tam tikrų metų administravimo įmokų dydžio. Detalią įmokų apskaičiavimo metodiką nustato draudimo įmonės savininko teises ir pareigas įgyvendinanti institucija.
4. Jeigu tam tikrais metais Pertvarkymo fondo dalyvių sumokėtų administravimo įmokų suma viršija draudimo įmonės tais metais patirtas išlaidas Pertvarkymo fondui administruoti, draudimo įmonė atitinkamai sumažina kitų metų planuojamas įmokas Pertvarkymo fondo dalyviams, o perviršį panaudoja kitų metų Pertvarkymo fondo administravimui finansuoti. Jeigu tam tikrais metais Pertvarkymo fondo dalyvių sumokėtų įmokų suma yra nepakankama Pertvarkymo fondo administravimo išlaidoms padengti, draudimo įmonė atitinkamai padidina kitų metų planuojamas įmokas ir dalį įmokų panaudoja ankstesnių metų įsiskolinimui padengti.
5. Pertvarkymo fondo dalyviai administravimo įmokas už einamuosius metus privalo pervesti į draudimo įmonės nurodytą sąskaitą ne vėliau kaip iki einamųjų metų sausio 15 dienos. Už praleistą terminą sumokėti administravimo įmokas Pertvarkymo fondo dalyviai privalo už kiekvieną pavėluotą dieną mokėti 0,02 procento delspinigius nuo nesumokėtos sumos. Pertvarkymo fondo dalyvių sumokėtos sumos pirmiausia užskaitomos delspinigiams sumokėti. Delspinigių sumokėjimas neatleidžia nuo pareigos sumokėti visą uždelstą sumą.
PENKTASIS SKIRSNIS
DRAUDIMO ĮMONĖ
Pakeistas skirsnio pavadinimas:

### b535179ba279
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 35 str. tekstas redakcijoje nuo 2016-01-01 skiriasi nuo ankstesnės (2015-12-03), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2015-12-03: finansuojamas iš Pertvarkymo fondo dalyvių mokamų administravimo įmokų. 2. Pertvarkymo fondo dalyvio administravimo įmokos metinė norma
Edition from 2016-01-01: finansuojamas iš Pertvarkymo fondo dalyvių mokamų administravimo įmokų. Kiti Lietuvos Respublikos finansinio tvarumo įstatymo 1 straipsnio 2 dalyje išvardyti subjektai moka įmokas Bendros pertvarkymo valdybos administracinėms išlaidoms finansuoti Reglamento (ES) Nr. 806/2014 ir jo įgyvendinamųjų teisės aktų nustatyta tvarka. 2. Pertvarkymo fondo dalyvio administravimo įmokos metinė norma

---

## Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas
Citing article, whole:
13 straipsnis. Atlyginimas už žemės savininko ir (ar) kito naudotojo nuostolius, patirtus atliekant statybinius tyrimus, visuomenės poreikiams paimamą turtą, šių nuostolių apskaičiavimo ir turto vertinimo tvarka
1. Paimant privačią žemę visuomenės poreikiams, žemės savininkui turi būti teisingai atlyginama už žemę pinigais pagal rinkos vertę. Žemės savininkui ir (ar) kitam naudotojui pinigais atlyginama paimamoje visuomenės poreikiams žemėje esančių sodinių, želdinių, medynų tūrio, negauto derliaus, įdėtų lėšų žemės ūkio produkcijai ir miškui auginti vertė, visi kiti savininko ir (ar) kito naudotojo nuostoliai, patirti dėl žemės sklypo ir jame statomų ar jau pastatytų statinių, įrenginių, dėl žemės sklype esančių sodinių ir želdinių paėmimo visuomenės poreikiams, taip pat iškėlimo iš visuomenės poreikiams paimamo turto išlaidos. Projektą įgyvendinančios institucijos ir žemės savininko ir (ar) kito naudotojo rašytiniu susitarimu neatlyginama paimamoje visuomenės poreikiams žemėje esančių sodinių, želdinių, medynų tūrio ar negauto derliaus vertė, jeigu žemės savininkui ir (ar) kitam naudotojui po atlikto turto vertinimo iš paimamo visuomenės poreikiams žemės sklypo paliekama pačiam išsikelti sodinius, želdinius, medynus ar nusiimti derlių.
2. Žemės savininkui ir (ar) kitam naudotojui taip pat atlyginami nuostoliai, patirti atliekant statybinius tyrimus. Vyriausybės tvirtinamos Vienkartinės ar periodinės kompensacijos, mokamos už naudojimąsi administraciniu aktu nustatytu žemės servitutu, tarnaujančiojo daikto savininkui ar valstybinės žemės patikėtiniui apskaičiavimo metodikos nuostatos mutatis mutandis taikomos apskaičiuojant nuostolius, patirtus dėl sunaikintų pasėlių ir sodinių, iškirsto miško. Nuostoliai, patirti dėl kito turto, sunaikinto atliekant statybinius tyrimus, apskaičiuojami šio straipsnio 4 dalyje nustatyta tvarka.
3. Paimamo žemės sklypo rinkos vertė apskaičiuojama pagal pagrindinę žemės naudojimo paskirtį ir naudojimo būdą, nustatytus iki juridinio fakto Nekilnojamojo turto registre apie pradėtą žemės paėmimo visuomenės poreikiams procedūrą įregistravimo. Už žemės sklype esančių sodinių, želdinių, medynų tūrį, negautą derlių, įdėtas lėšas žemės ūkio produkcijai ir miškui auginti atlyginama pinigais pagal rinkos vertę. Jeigu visuomenės poreikiams paimamas statiniais ar įrenginiais užstatomas ar užstatytas žemės sklypas, už jau pastatytus ar statomus šiame žemės sklype asmenims nuosavybės teise priklausančius statinius ar įrenginius turi būti atlyginama pinigais pagal rinkos vertę. Jeigu visuomenės poreikiams paimamas žemės sklypas, kuriame vykdoma ūkinė komercinė veikla, žemės savininkui ir (ar) kitam naudotojui atlyginami nuostoliai, susiję su ūkinės komercinės veiklos paimamame visuomenės poreikiams žemės sklype nutraukimu ar jos apribojimu. Apskaičiuojant visuomenės poreikiams paimamo žemės sklypo, jame esančių statinių ir įrenginių rinkos vertę, turi būti atsižvelgiama į žemės verčių žemėlapiuose į tą pačią žemės verčių zoną patenkančių žemės sklypų, statinių ir įrenginių sandoriuose, sudarytuose nuo specialiojo plano, kurio pagrindu buvo pradėta žemės paėmimo visuomenės poreikiams procedūra, patvirtinimo iki turto vertės nustatymo dienos, nurodytų tokių nekilnojamųjų daiktų kainų pokytį.
>>> 4. Paimamo visuomenės poreikiams turto vertė ir šiame straipsnyje nurodyti nuostoliai, išskyrus atliekant statybinius tyrimus patirtus nuostolius dėl sunaikintų pasėlių, sodinių, želdinių, iškirsto miško, apskaičiuojami taikant Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nustatytą individualaus turto vertinimo būdą. Turto vertinimo metodas parenkamas atsižvelgiant į turto ir verslo vertinimą reglamentuojančius teisės aktus. Jeigu visuomenės poreikiams paimamas gyvenamuoju namu užstatytas žemės sklypas, nuostolių už gyvenamąjį namą suma apskaičiuojama atliekant individualų turto vertinimą bent dviem turto vertinimo metodais, parinktais pagal turto ir verslo vertinimą reglamentuojančius teisės aktus. Namo savininkui ir (ar) kitam naudotojui atlyginama ta verte, kuri yra didesnė. Visuomenės poreikiams paimamo turto vertė įforminama parengiant turto vertinimo ataskaitą. Visuomenės poreikiams paimamo turto vertinimo ataskaita galioja 12 mėnesių nuo jos parengimo dienos. Jeigu per jos galiojimo laikotarpį žemės paėmimo visuomenės poreikiams projektas nepatvirtinamas, projektą įgyvendinanti institucija privalo atnaujinti turto vertinimo ataskaitą.
5. Atlyginimas už žemės savininko ir (ar) kito naudotojo nuostolius, patirtus atliekant statybinius tyrimus, pervedamas kartu su atlyginimu už paimamą visuomenės poreikiams žemę ir kitą turtą.
6. Visuomenės poreikiams paimamo turto vertinimą ir nuostolių, patirtų atliekant statybinius tyrimus, apskaičiavimą užsako ir už šiuos darbus sumoka projektą įgyvendinanti institucija.
7. Nacionalinės žemės tarnybos ir (ar) projektą įgyvendinančios institucijos, ir (ar) žemės ir (arba) turto savininko, ir (ar) patikėtinio, ir (ar) kito naudotojo rašytiniu susitarimu išlaidos už inžinerinių statinių ir (arba) įrenginių iškėlimą iš visuomenės poreikiams paimamo žemės sklypo neatlyginamos, jeigu projektą įgyvendinančios institucijos įgaliotas subjektas inžinerinių statinių ir (arba) įrenginių iškėlimą įvykdo projekto, kuriam įgyvendinti paimama žemė visuomenės poreikiams, įgyvendinimo metu.
IV SKYRIUS
PAIMTOS VISUOMENĖS POREIKIAMS ŽEMĖS NAUDOJIMAS

### c7663ce78ebb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## LIETUVOS RESPUBLIKOS Į S T A T Y M A S DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES
Citing article, long: the part in question whole, the rest shortened:
146 straipsnis. Įstatymo įgyvendinimas
1. Šio Įstatymo įgyvendinimo tvarką nustato Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ įgyvendinimo įstatymas.
2. Įsigaliojus šiam Įstatymui, netenka galios:
1) Lietuvos Respublikos įstatymas „Dėl pabėgėlių Lietuvos Respublikoje statuso“ (Žin., 1995, Nr. 63-1578);
2) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 15 straipsnio papildymo įstatymas (Žin., 1996, Nr. 29-707);
3) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 18 straipsnio pripažinimo netekusiu galios ir 19 straipsnio pakeitimo įstatymas (Žin., 1997 […]
4) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 5 straipsnio papildymo įstatymas (Žin., 1998, Nr. 65-1879);
5) Lietuvos Respublikos įstatymas „Dėl užsieniečių teisinės padėties“ (Žin., 1998, Nr. 115-3236);
6) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ 5, 7, 10, 14 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1999, Nr. 89-2618);
7) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ 19 ir 26 straipsnių papildymo ir pakeitimo įstatymas (Žin., 2000, Nr. 5-125);
8) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ pakeitimo įstatymas (Žin., 2000, Nr. 56-1651);
9) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ 7 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 92-2865);
10) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ pakeitimo įstatymas (Žin., 2000, Nr. 56-1651);
11) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 8, 9 ir 11 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 92-2859);
12) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ pakeitimo ir papildymo įstatymas (Žin., 2001, Nr. 55-1944);
13) Lietuvos Respublikos įstatymo „Dėl pabėgėlio statuso“ 2, 4, 5, 6, 8, 9, 10, 11, 13, 14, 17, 18, 22, 26 straipsnių pakeitimo bei papildymo ir Įstatymo papildymo 12^(1) […]
14) Lietuvos Respublikos įstatymo „Dėl pabėgėlio statuso“ 4 ir 7 straipsnių pakeitimo įstatymas (Žin., 2003, Nr. 38-1688).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
LAIKINAI EINANTIS
RESPUBLIKOS PREZIDENTO PAREIGAS ARTŪRAS PAULAUSKAS
Lietuvos Respublikos
įstatymo „Dėl užsieniečių
teisinės padėties“
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1985 m. birželio 14 d. Šengeno susitarimas tarp Beniliukso ekonominės sąjungos valstybių, Vokietijos Federacinės Respublikos ir Prancūzijos Respublikos Vyriausybių dėl […]
2. 1990 m. birželio 19 d. Konvencija dėl 1985 m. birželio 14 d. Šengeno susitarimo, sudaryto tarp Beniliukso ekonominės sąjungos valstybių, Vokietijos Federacinės Respubl […]
3. 2001 m. gegužės 28 d. Tarybos direktyva 2001/40/EB dėl abipusio sprendimų dėl trečiųjų šalių piliečių išsiuntimo pripažinimo.
4. 2001 m. liepos 20 d. Tarybos direktyva 2001/55/EB dėl minimalių normų suteikiant perkeltiesiems asmenims laikiną apsaugą esant masiniam jų srautui ir dėl priemonių, sk […]
5. 2002 m. birželio 13 d. Tarybos reglamentas (EB) Nr. 1030/2002, nustatantis vienodą leidimų apsigyventi trečiųjų šalių piliečiams formą, su paskutiniais pakeitimais, pa […]
6. 2003 m. rugsėjo 22 d. Tarybos direktyva 2003/86/EB dėl teisės į šeimos susijungimą.
7. 2003 m. lapkričio 25 d. Tarybos direktyva 2003/109/EB dėl trečiųjų valstybių piliečių, kurie yra ilgalaikiai gyventojai, statuso su paskutiniais pakeitimais, padarytai […]
8. 2003 m. lapkričio 25 d. Tarybos direktyva 2003/110/EB dėl pagalbos tranzito, susijusio su išsiuntimu oro transportu, atvejais.
9. 2004 m. vasario 23 d. Tarybos sprendimas 2004/191/EB, nustatantis finansinių skirtumų, atsirandančių dėl Direktyvos 2001/40/EB dėl abipusio sprendimų dėl trečiųjų šali […]
10. 2004 m. balandžio 29 d. Europos Parlamento ir Tarybos direktyva 2004/38/EB dėl Sąjungos piliečių ir jų šeimos narių teisės laisvai judėti ir gyventi valstybių narių t […]
11. 2004 m. balandžio 29 d. Tarybos direktyva 2004/81/EB dėl leidimo gyventi šalyje išdavimo trečiųjų šalių piliečiams, kurie yra prekybos žmonėmis aukos arba kurie dalyv […]
12. 2004 m. gruodžio 13 d. Tarybos reglamentas (EB) Nr. 2252/2004 dėl valstybių narių išduodamų pasų ir kelionės dokumentų apsauginių savybių ir biometrikos standartų su  […]
13. 2006 m. gruodžio 20 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1987/2006 dėl antrosios kartos Šengeno informacinės sistemos (SIS II) sukūrimo, veikimo ir n […]
14. 2008 m. liepos 9 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 767/2008 dėl Vizų informacinės sistemos (VIS) ir apsikeitimo duomenimis apie trumpalaikes vizas […]
15. 2008 m. gruodžio 16 d. Europos Parlamento ir Tarybos direktyva 2008/115/EB dėl bendrų nelegaliai esančių trečiųjų šalių piliečių grąžinimo standartų ir tvarkos valsty […]
16. Neteko galios nuo 2022-08-01
Punkto naikinimas:
17. 2009 m. birželio 18 d. Europos Parlamento ir Tarybos direktyva 2009/52/EB, kuria numatomi sankcijų ir priemonių nelegaliai esančių trečiųjų šalių piliečių darbdaviams […]
18. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 810/2009, nustatantis Bendrijos vizų kodeksą (Vizų kodeksas), su paskutiniais pakeitimais, pad […]
19. 2011 m. gruodžio 13 d. Europos Parlamento ir Tarybos direktyva 2011/95/ES dėl trečiųjų šalių piliečių ar asmenų be pilietybės priskyrimo prie tarptautinės apsaugos ga […]
20. Neteko galios nuo 2026-05-22
Punkto naikinimas:
21. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 603/2013 dėl Eurodac sistemos pirštų atspaudams lyginti sukūrimo siekiant veiksmingai taikyt […]
22. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 604/2013, kuriuo išdėstomi valstybės narės, atsakingos už trečiosios šalies piliečio arba as […]
23. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/32/ES dėl tarptautinės apsaugos suteikimo ir panaikinimo bendros tvarkos (nauja redakcija).
24. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/33/ES, kuria nustatomos normos dėl tarptautinės apsaugos prašytojų priėmimo (nauja redakcija).
25. 2014 m. vasario 26 d. Europos Parlamento ir Tarybos direktyva 2014/36/ES dėl trečiųjų šalių piliečių atvykimo ir buvimo tikslu dirbti sezoniniais darbuotojais sąlygų.
26. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos direktyva 2014/54/ES dėl priemonių, kad darbuotojai galėtų lengviau naudotis laisvo darbuotojų judėjimo teisėmis […]
27. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 516/2014, kuriuo įsteigiamas Prieglobsčio, migracijos ir integracijos fondas ir iš dalies k […]
28. 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyva 2014/66/ES dėl bendrovės viduje perkeliamų trečiųjų šalių piliečių atvykimo ir apsigyvenimo sąlygų.
29. 2016 m. kovo 9 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/399 dėl taisyklių, reglamentuojančių asmenų judėjimą per sienas, Sąjungos kodekso (Šengeno sienų  […]
30. 2016 m. gegužės 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/801 dėl trečiųjų šalių piliečių atvykimo ir gyvenimo mokslinių tyrimų, studijų, stažavimosi, s […]
31. 2018 m. rugsėjo 12 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1240, kuriuo sukuriama Europos kelionių informacijos ir leidimų sistema (ETIAS) ir iš dalies […]
32. 2018 m. lapkričio 14 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1806, nustatantis trečiųjų šalių, kurių piliečiai, kirsdami išorines sienas, privalo turėt […]
33. 2018 m. lapkričio 28 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1860 dėl Šengeno informacinės sistemos naudojimo neteisėtai esančių trečiųjų šalių pilieči […]
34. 2018 m. lapkričio 28 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1861 dėl Šengeno informacinės sistemos (SIS) sukūrimo, eksploatavimo ir naudojimo patikrin […]
35. Neteko galios nuo 2026-05-22
36. 2021 m. spalio 20 d. Europos Parlamento ir Tarybos direktyva (ES) 2021/1883 dėl trečiųjų šalių piliečių atvykimo ir apsigyvenimo siekiant dirbti aukštos kvalifikacijo […]
37. 2024 m. balandžio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1233 dėl vienos prašymų išduoti vieną leidimą trečiųjų valstybių piliečiams gyventi ir dirbt […]
38. 2024 m. birželio 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1712, kuria iš dalies keičiama Direktyva 2011/36/ES dėl prekybos žmonėmis prevencijos, kovos  […]
39. 2025 m. birželio 12 d. Tarybos reglamentas (ES) 2025/1208 dėl Sąjungos piliečių tapatybės kortelių ir Sąjungos piliečiams bei jų šeimos nariams, kurie naudojasi laisv […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ 2, 6, 7, 8, 11, 17, 18, 21, 25, 26, 28, 33, 34, 35, 40, 43, 46, 50, 51, 53, 54, 55, 56, 64, 79, 88, 90, 93, 97, 99, 100, 101, […]
2.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ 2, 5, 8, 26, 32, 35, 40, 43, 46, 50, 53, 71, 72, 90, 99, 104, 113, 124, 125, 126, 127, 131, 133, 134 STRAIPSNIŲ, III SKYRIAUS […]
Šio įstatymo 1 straipsnio 4–7 dalys, 2–6 ir 21–27 straipsniai įsigalioja nuo visiško 1990 m. birželio 19 d. Konvencijos dėl 1985 m. birželio 14 d. Šengeno susitarimo, sud […]
3.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ 2, 4, 5, 8, 10, 11, 21, 26, 34, 35, 43, 45, 51, 53, 62, 63, 64, 80, 81, 93, 101, 102, 106, 125 IR 140(1) STRAIPSNIŲ PAKEITIMO […]
4.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 2, 19, 77, 113, 114, 125, 126, 127, 128, 129, 132, 133, 139 STRAIPSNIŲ IR ĮSTATYMO PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 3 dalį, įsigalioja 2012 m. vasario 1 d.
Procedūros dėl neteisėtai į Lietuvos Respubliką atvykusių ar neteisėtai joje esančių užsieniečių, pradėtos iki šio įstatymo įsigaliojimo, užbaigiamos pagal iki šio įstaty […]
5.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 1 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 1, 2, 6, 9, 10, 11, 12(1), 17, 19, 21, 22, 24, 26, 33, 37, 38, 40, 43, 49(1), 50, 53, 54, 55, 57, 58, 89, 97, 98, 99, 100, 10 […]
Šis įstatymas, išskyrus šio straipsnio 4 dalį, įsigalioja 2013 m. sausio 1 d.
Prašymai, pateikti iki šio įstatymo įsigaliojimo dienos, baigiami nagrinėti pagal iki šio įstatymo įsigaliojimo dienos galiojusią tvarką.
Europos Sąjungos valstybės narės piliečio šeimos nario leidimai gyventi Lietuvos Respublikoje, išduoti iki šio įstatymo įsigaliojimo, galioja leidimuose nurodytą laiką.
7.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 2, 53, 101 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
8.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 26, 33, 40, 41, 53, 104, 109, 113, 125 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 3, 4, 5, 6, 8, 9 straipsnius ir šio straipsnio 2 dalį, įsigalioja 2014 m. sausio 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 2, 4, 19, 21, 26, 32, 33, 34, 35, 36, 40, 43, 44, 44-1, 45, 46, 49-2, 50, 51, 57, 58, 62, 64 […]
Šis įstatymas, išskyrus šio straipsnio 5 dalį, įsigalioja 2014 m. lapkričio 1 d.
Užsieniečių prašymai išduoti ar pakeisti leidimą laikinai gyventi Lietuvos Respublikoje, pateikti iki šio įstatymo įsigaliojimo, baigiami nagrinėti ir sprendimai išduoti  […]
Jeigu užsieniečiui leidimas laikinai gyventi Lietuvos Respublikoje buvo išduotas iki šio įstatymo įsigaliojimo galiojusio Lietuvos Respublikos įstatymo „Dėl užsieniečių t […]
Pagal prašymus, pateiktus iki šio įstatymo įsigaliojimo, Lietuvos darbo birža prie Socialinės apsaugos ir darbo ministerijos sprendimus dėl užsieniečio darbo atitikties L […]
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 45 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 11 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 4, 24, 26, 35, 55, 90, 93, 106, 127, 140, 140-1 straipsnių, X skyriaus pavadinimo pakeitimo  […]
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 12-1, 19, 44, 57, 61, 62, 63 straipsnių ir priedo pakeitimo ir Įstatymo papildymo 62-1 st […]
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 133 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 44, 44-1, 45, 57, 58, 60, 62, 62-1, 101, 105 ir 106 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 45 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2 ir 53 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 58, 64, 71 ir 88 straipsnių pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymo Nr. XIII-2338 28 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1, 2, 142 straipsnių pakeitimo ir Įstatymo papildymo X-1 skyriumi įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 straipsnio pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 133 straipsnio pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 straipsnio pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 5, 71, 76, 77, 79, 113, 131, 136, 138, 139, 140 straipsnių pakeitimo ir Įstatymo papildymo I […]
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 67 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 3, 5, 26, 32, 40, 50, 67, 71, 76, 77, 79, 113, 125, 126, 130-1, 136, 138, 139, 140 straip […]
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 11, 19, 23, 26, 35, 53, 62, 98-1, 124, 125, 133, 140-3 straipsnių, III skyriaus pirmojo s […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 32, 64, 68 ir 108 straipsnių pakeitimo ir Įstatymo X-2 skyriaus papildymo ketvirtuoju skirsn […]
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 36 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 32 straipsnio pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 4, 67, 140-8, 140-12 straipsnių pakeitimo ir 140-11, 140-17 straipsnių pripažinimo netekusia […]
33.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT53-A-N6/2023, 2023-06-07, paskelbta TAR 2023-06-07, i. k. 2023-11301
Dėl Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ nuostatų atitikties Lietuvos Respublikos Konstitucijai
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 140-1 straipsnio pakeitimo įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 5, 79, 113, 115, 125, 126, 130-1, 140-8, 140-10, 140-13, 140-14 ir 140-19 straipsnių pakeiti […]
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 3, 4, 5, 11, 21, 22-1, 26, 28, 32, 44, 58, 62, 67, 71, 79, 85, 94, 99, 100, 101, 102, 103 […]
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 5, 21-1, 26, 28, 33, 35, 36, 40, 44, 44-1, 49-5, 50, 53, 57, 57-1, 58, 59, 61, 62, 62-1, 63, […]
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 45 straipsnio pakeitimo įstatymas
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 62, 63 ir 94 straipsnių pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 ir 44 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 32 straipsnio pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 57-1 straipsnio pakeitimo įstatymas

### x7716d2ff076
Tool says: the number of a cited EU act is written the wrong way.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-10-29, number: 93/96, number_year: 1993

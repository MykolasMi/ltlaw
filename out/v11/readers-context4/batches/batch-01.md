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

## Lietuvos Respublikos laukinės gyvūnijos įstatymas
Citing article, whole:
18 straipsnis. Invazinių rūšių kontrolės taryba
1. Invazinių rūšių kontrolės taryba teikia pasiūlymus Aplinkos ministerijai, Aplinkos ministerijos įgaliotoms institucijoms, koordinuojančioms ir įgyvendinančioms invazinių rūšių valdymą ir kontrolę, laukinių gyvūnų bei jų hibridų naudojimą ir kontrolę, dėl invazinių rūšių plitimo prevencijos, mokslinių tyrimų ir eksperimentinės plėtros, šių rūšių valdymo ir veiksmų planų, gausos reguliavimo ir naikinimo priemonių ir programų kūrimo ir įgyvendinimo, dėl teisės aktų, susijusių su invazinėmis rūšimis, rengimo, pakeitimo ar papildymo, teikia rekomendacijas, pasiūlymus ir išvadas dėl laukinių gyvūnų bei jų hibridų perkėlimo, introdukcijos ir reintrodukcijos, taip pat teikia pasiūlymus dėl invazinių rūšių įvežimo į Lietuvos Respubliką ir jų naudojimo.
>>> 2. Invazinių rūšių kontrolės tarybą sudaro Aplinkos ministerijos, Aplinkos ministerijos įgaliotų institucijų, Valstybinės maisto ir veterinarijos tarnybos, Žemės ūkio ministerijos, Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos, Žuvininkystės tarnybos prie Lietuvos Respublikos žemės ūkio ministerijos, Lietuvos Respublikos sveikatos apsaugos ministerijos ar jos įgaliotos institucijos, mokslo ir studijų institucijų atstovai.

### 2fd6894b4f2d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos laukinės gyvūnijos įstatymas

---

## Lietuvos Respublikos viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įstatymas
Citing article, whole:
53 straipsnis. Pirkimo sutarties ar preliminariosios sutarties keitimas jos galiojimo laikotarpiu
1. Pirkimo sutartis ar preliminarioji sutartis jos galiojimo laikotarpiu gali būti keičiama neatliekant naujos pirkimo procedūros pagal šį įstatymą, kai yra bent vienas iš šių atvejų:
1) kai pakeitimas, neatsižvelgiant į jo piniginę vertę, iš anksto buvo aiškiai, tiksliai ir nedviprasmiškai suformuluotas pirkimo dokumentuose nustatant pirkimo sutarties ar preliminariosios sutarties peržiūros, įskaitant kainos indeksavimą, atlyginimų darbuotojams peržiūrą, sąlygas ar pasirinkimo galimybes, įskaitant sutarties termino, perkamo kiekio, apimties, objekto pakeitimą. Pirkimo dokumentuose turi būti nurodytas galimų pakeitimų ar pasirinkimo galimybių mastas, pobūdis ir aplinkybės, kuriomis tai gali būti atliekama. Neleidžiami tokie pakeitimai ar pasirinkimo galimybės, dėl kurių iš esmės pasikeistų pirkimo sutarties ar preliminariosios sutarties pobūdis;
2) kai pirkimo sutarties ar preliminariosios sutarties šalis, su kuria perkančioji organizacija sudarė sutartį, pakeičiama nauja sutarties šalimi dėl bent vienos iš šių priežasčių:
a) įgyvendinant pirkimo dokumentuose iš anksto nedviprasmiškai, laikantis šios dalies 1 punkte nustatytų reikalavimų, suformuluotą pirkimo sutarties ar preliminariosios sutarties peržiūros sąlygą ar pasirinkimo galimybę;
b) dėl pradinio tiekėjo reorganizavimo, restruktūrizavimo ar bankroto procedūros naujas tiekėjas, atitinkantis anksčiau pirkimo dokumentuose nustatytus kvalifikacinius reikalavimus, visiškai arba iš dalies perima pradinio tiekėjo teises ir pareigas. Toks tiekėjo pakeitimas negali lemti kitų esminių sutarties pakeitimų ir taip negali būti siekiama išvengti šio įstatymo taikymo;
>>> 3) kai pakeitimas, neatsižvelgiant į jo vertę, nėra esminis, kaip nustatyta šio straipsnio [[2 dalyje]].
2. Pirkimo sutarties ar preliminariosios sutarties pakeitimas jos galiojimo laikotarpiu laikomas esminiu pagal šio straipsnio 1 dalies 3 punktą, kai juo pakeičiamas pirkimo sutarties ar preliminariosios sutarties bendrasis pobūdis. Bet kuriuo atveju esminiais pirkimo sutarties ar preliminariosios sutarties pakeitimais laikomi tokie pakeitimai, kai tenkinama bent viena iš šių sąlygų (šio straipsnio 1 dalyje nurodytais atvejais į šias sąlygas neatsižvelgiama):
1) pakeitimu nustatoma nauja sąlyga, kurią įtraukus į pradinį pirkimą būtų galima priimti kitų kandidatų paraiškas, dalyvių pasiūlymus ar pirkimas sudomintų daugiau tiekėjų;
2) dėl pakeitimo ekonominė pirkimo sutarties ar preliminariosios sutarties pusiausvyra pasikeičia tiekėjo, su kuriuo sudaryta ši sutartis, naudai taip, kaip nebuvo aptarta pradinėje sutartyje;
3) dėl pakeitimo labai padidėja pirkimo sutarties ar preliminariosios sutarties apimtis.
3. Jeigu pirkimo sutarties ar preliminariosios sutarties pakeitimas atliekamas kitais, negu apibrėžti šio straipsnio 1 dalyje, atvejais, tokiam pakeitimui atlikti turi būti atliekama nauja pirkimo procedūra pagal šio įstatymo reikalavimus.

### 9d0775e46082
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 53 str. 1 d. 3 p. siunčia į 53 str. 2 d., o 53 str. 2 d. ( viešųjų pirkimų, atliekamų gynybos ir saugumo sri) siunčia atgal į 53 str. 1 d.
Reference: „2 dalyje“ at 53 str. 1 d. 3 p.
The other provision (53 str. 2 d.): Bet kuriuo atveju esminiais pirkimo sutarties ar preliminariosios sutarties pakeitimais laikomi tokie pakeitimai, kai tenkinama bent viena iš šių sąlygų (šio straipsnio 1 dalyje nurodytais atvejais į šias sąlygas neatsižvelgiama):
Adopted / register number of the citing law: Lietuvos Respublikos viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įstatymas

---

## Lietuvos Respublikos kibernetinio saugumo įstatymas
Citing article, whole:
34 straipsnis. Nacionalinė kibernetinio saugumo sertifikavimo institucija
1. Nacionalinis kibernetinio saugumo centras vykdo Reglamente (ES) 2019/881 nustatytas nacionalinės kibernetinio saugumo sertifikavimo institucijos funkcijas, turi nacionalinės kibernetinio saugumo sertifikavimo institucijos įgaliojimus.
2. Nacionalinis kibernetinio saugumo centras, vykdydamas nacionalinės kibernetinio saugumo sertifikavimo institucijos funkcijas:
1) turi teisę neatlygintinai iš atitikties vertinimo įstaigų, Europos kibernetinio saugumo sertifikatų turėtojų, Europos Sąjungos atitikties pareiškimus išduodančių subjektų, valstybės ir savivaldybių institucijų ir įstaigų gauti visą nacionalinės kibernetinio saugumo sertifikavimo institucijos funkcijoms vykdyti reikalingą informaciją, dokumentų kopijas ir nuorašus, duomenų kopijas, taip pat susipažinti su visais duomenimis ir dokumentais;
>>> 2) nustato įgaliojimų atitikties vertinimo įstaigoms pagal Reglamento (ES) 2019/881 60 straipsnio 3 dalį (toliau – papildomi įgaliojimai) suteikimo, apribojimo ir sustabdymo, papildomų įgaliojimų apribojimo ir sustabdymo panaikinimo, papildomų įgaliojimų atšaukimo tvarką, teikia papildomus įgaliojimus, juos apriboja, sustabdo arba atšaukia šio įstatymo [[35 straipsnyje]] nustatytais atvejais;
3) Viešojo administravimo įstatymo nustatyta tvarka nagrinėja Reglamento (ES) 2019/881 58 straipsnio 7 dalies f punkte nurodytus skundus;
4) Reglamente (ES) 2019/881, šio įstatymo 36^ straipsnyje ir Nacionalinio kibernetinio saugumo centro nustatyta tvarka atlieka tyrimus, kaip laikomasi Reglamento (ES) 2019/881 III antraštinės dalies ar Europos kibernetinio saugumo sertifikavimo schemų, kurios taikomos informacinių ir ryšių technologijų produktų, informacinių ir ryšių technologijų paslaugų, informacinių ir ryšių technologijų procesų sertifikavimui, nuostatų;
5) atlikdamas šios dalies 4 punkte nurodytus tyrimus, turi teisę įeiti į atitikties vertinimo įstaigų ir Europos kibernetinio saugumo sertifikatų turėtojų patalpas (tarp jų ir nuomojamas ar naudojamas kitais pagrindais), ne ilgesniam kaip 30 kalendorinių dienų terminui paimti dokumentų kopijas ir nuorašus, duomenų kopijas ir kitus daiktus, reikalingus atliekant tyrimus. Įeiti į juridinio asmens patalpas (tarp jų ir nuomojamas ar naudojamas kitais pagrindais) galima tik juridinio asmens darbo laiku, pateikus tarnybinį pažymėjimą. Įeiti į fiziniam asmeniui priklausančias patalpas (tarp jų ir nuomojamas ar naudojamas kitais pagrindais) galima tik pateikus teismo nutartį dėl leidimo įeiti į fiziniam asmeniui priklausančias patalpas;
6) atlikdamas šios dalies 4 punkte nurodytus tyrimus, turi teisę gauti žodinius ir rašytinius tikrinamų juridinių ir fizinių asmenų paaiškinimus ir reikalauti, kad jie atvyktų į nacionalinės kibernetinio saugumo sertifikavimo institucijos patalpas duoti paaiškinimų;
7) atlieka kitas Lietuvos Respublikos teisės aktuose nustatytas funkcijas kibernetinio saugumo sertifikavimo srityje.
3. Nacionalinio kibernetinio saugumo centro prašymai dėl teismo leidimo įeiti į fiziniam asmeniui priklausančias patalpas (tarp jų ir nuomojamas ar naudojamas kitais pagrindais) nagrinėjami Civilinio proceso kodekso XXXIX skyriuje nustatyta tvarka.

### 4e1ab0eebc51
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 34 str. 2 d. 2 p. siunčia į 35 str., o 35 str. 1 d. ( kibernetinio saugumo įstatymas) siunčia atgal į 34 str. 2 d. 2 p.
Reference: „35 straipsnyje“ at 34 str. 2 d. 2 p.
The other provision (35 str. 1 d.): Atitikties vertinimo įstaigoms papildomi įgaliojimai suteikiami, apribojami ir sustabdomi, papildomų įgaliojimų apribojimas ir sustabdymas panaikinamas, papildomi įgaliojimai atšaukiami šiame straipsnyje ir šio įstatymo 34 straipsnio 2 dalies 2 punkte nurodytame teisės akte nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos kibernetinio saugumo įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
21 straipsnis. Įstatymo taikymas
1. Kai asmuo iki šio įstatymo įsigaliojimo įgijo teisę gauti socialinio draudimo netekto darbingumo pensiją ar socialinio draudimo senatvės pensiją neįgaliajam, įsigaliojus šiam įstatymui Valstybinio socialinio draudimo fondo administravimo įstaigos šias socialinio draudimo pensijas skiria vadovaudamosi iki šio įstatymo įsigaliojimo dienos galiojusiomis Lietuvos Respublikos socialinio draudimo pensijų įstatymo nuostatomis, jeigu asmuo dėl nurodytų socialinio draudimo pensijų skyrimo į Valstybinio socialinio draudimo fondo administravimo įstaigą kreipiasi nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 31 d., o jeigu kreipiasi 2025 m. sausio 1 d. ar vėliau – jo kreipimosi metu galiojančiomis Socialinio draudimo pensijų įstatymo nuostatomis.
2. Iki šio įstatymo įsigaliojimo ir vadovaujantis šio straipsnio 1 dalimi paskirtos socialinio draudimo netekto darbingumo pensijos mokamos vadovaujantis jų mokėjimo metu galiojančiomis Socialinio draudimo pensijų įstatymo nuostatomis.
3. Iki šio įstatymo įsigaliojimo ir vadovaujantis šio straipsnio 1 dalimi paskirtos socialinio draudimo senatvės pensijos neįgaliajam, įsigaliojus šiam įstatymui, mokamos tokia pačia tvarka kaip ir įsigaliojus šiam įstatymui paskirtos socialinio draudimo senatvės pensijos asmeniui su negalia.
4. Kai asmuo iki šio įstatymo įsigaliojimo kreipėsi į Valstybinio socialinio draudimo fondo administravimo įstaigą dėl socialinio draudimo netekto darbingumo pensijos arba socialinio draudimo senatvės pensijos neįgaliajam paskyrimo, tačiau, vadovaujantis iki šio įstatymo įsigaliojimo galiojusiomis Socialinio draudimo pensijų įstatymo nuostatomis, teisę gauti nurodytas pensijas būtų įgijęs ne anksčiau kaip 2024 m. sausio 1 d., įsigaliojus šiam įstatymui jo kreipimasis baigiamas nagrinėti vadovaujantis šio įstatymo nuostatomis, priimant sprendimą dėl atitinkamai socialinio draudimo negalios pensijos arba socialinio draudimo senatvės pensijos asmeniui su negalia skyrimo ir mokėjimo.
5. Įsigaliojus šiam įstatymui, kai asmeniui, kuriam iki 2023 m. gruodžio 31 d. paskirta socialinio draudimo senatvės pensija neįgaliajam, kurios mokėjimas Socialinio draudimo pensijų įstatyme nustatyta tvarka tęsiamas ir jam sukakus Socialinio draudimo pensijų įstatyme nustatytą socialinio draudimo senatvės pensijos amžių, po 2024 m. sausio 1 d. nustatomas dalyvumo lygis, perskaičiuojant asmeniui paskirtą socialinio draudimo senatvės pensiją neįgaliajam ir ją mokant mutatis mutandis taikomos Socialinio draudimo pensijų įstatymo 34 straipsnio 4 ir 5 dalių nuostatos. Jeigu taikant Socialinio draudimo pensijų įstatymo 34 straipsnio 4 ir 5 dalių nuostatas vietoj socialinio draudimo senatvės pensijos neįgaliajam asmeniui turi būti mokama senatvės pensija, apskaičiuojant senatvės pensiją mutatis mutandis taikomos Socialinio draudimo pensijų įstatymo 34 straipsnio 1 dalies nuostatos.
>>> 6. Įsigaliojus šiam įstatymui, kai asmeniui skiriant socialinio draudimo negalios pensiją būtina įvertinti socialinio draudimo netekto darbingumo ar invalidumo pensijos gavimo laiką iki 2017 m. gruodžio 31 d., mutatis mutandis taikomas Socialinio draudimo pensijų įstatymo 47 straipsnis.
7. Įsigaliojus šiam įstatymui, kai asmeniui skiriant socialinio draudimo negalios pensiją būtina įvertinti pagal nuo 2018 m. sausio 1 d. įsigaliojusias Socialinio draudimo pensijų įstatymo nuostatas paskirtos socialinio draudimo netekto darbingumo pensijos gavimo laiką, mutatis mutandis taikomas Socialinio draudimo pensijų įstatymo 49 straipsnis.
8. Įsigaliojus šiam įstatymui, kai asmeniui skiriant socialinio draudimo negalios pensiją būtina atsižvelgti į asmens 1994–2017 metais įgytus apskaitos vienetus, mutatis mutandis taikomas Socialinio draudimo pensijų įstatymo 52 straipsnis.
9. Įsigaliojus šiam įstatymui, kai asmuo, gaunantis ištarnauto laiko pensiją, įgyja teisę gauti socialinio draudimo negalios, senatvės arba senatvės asmeniui su negalia pensiją, vietoj ištarnauto laiko pensijos skiriant socialinio draudimo negalios, senatvės arba senatvės asmeniui su negalia pensiją ar perskaičiuojant ištarnauto laiko pensiją, taikomas Socialinio draudimo pensijų įstatymo 58 straipsnis.
>>> 10. Įsigaliojus šiam įstatymui, pirmą kartą naujinant iki 2017 m. gruodžio 31 d. paskirtas netekto darbingumo (invalidumo) pensijas, įvertinami šių pensijų gavėjų nuo paskutinio jų skyrimo (skyrimo iš naujo), bet ne anksčiau kaip nuo 2018 m. sausio 1 d., iki šių pensijų naujinimo metų sausio 1 d. įgyti socialinio draudimo laikotarpiai.
11. Įsigaliojus šiam įstatymui, dėl socialinio draudimo pensijos besikreipiantiems asmenims, kurie teisę gauti socialinio draudimo pensiją įgijo iki 2023 m. gruodžio 31 d., tačiau nuo teisės į pensiją atsiradimo iki kreipimosi dėl pensijos skyrimo praėjo daugiau kaip 6 mėnesiai, pensija už praėjusį laikotarpį skiriama ir išmokama vadovaujantis Socialinio draudimo pensijų įstatymo 41 straipsnio 2 dalimi.
12. Kituose teisės aktuose vartojama sąvoka „socialinio draudimo netekto darbingumo pensija“ tolygi sąvokai „socialinio draudimo negalios (netekto darbingumo) pensija“, sąvoka „socialinio draudimo senatvės pensija neįgaliajam“ – sąvokai „socialinio draudimo senatvės pensija asmeniui su negalia“.
13. Pagal šį įstatymą skiriamos socialinio draudimo negalios pensijos ir socialinio draudimo senatvės pensijos asmenims su negalia jų gavėjams pradedamos mokėti ne vėliau kaip 2024 m. liepos 31 d., kartu išmokant nuo 2024 m. sausio 1 d. susidariusias pensijų nepriemokas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xcf1de87b459
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 2017-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x1e2530d510c
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 2017-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos valstybinių socialinio draudimo senatvės ir invalidumo pensijų dalies išmokėjimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šis įstatymas nustato valstybinių socialinio draudimo senatvės ir invalidumo pensijų dalies išmokėjimo sąlygas ir tvarką tiems šių pensijų gavėjams, kurie po pensijos paskyrimo laikotarpiu nuo 1995 m. sausio 1 d. iki 2002 m. gruodžio 31 d. (toliau – nurodytasis laikotarpis) turėjo draudžiamųjų pajamų, dėl kurių dydžio pagal tuo metu galiojusias Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo nuostatas jiems buvo mokama ne visa paskirta valstybinė socialinio draudimo senatvės ar invalidumo pensija.

### x019f0ac15bd
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2007-11-06 | limit: 2002-12-31, adopted: 2007-11-06
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių socialinio draudimo senatvės ir invalidumo pensijų dalies išmokėjimo įstatymas

---

## Lietuvos Respublikos karinės jėgos naudojimo statuto patvirtinimo įstatymas
Citing article, whole:
3 straipsnis. Statuto taikymas
1. Statutas taikomas asmenims, kurie Lietuvos Respublikos įstatymų ir kitų teisės aktų nustatyta tvarka turi teisę priimti sprendimus panaudoti karinę jėgą, taip pat kariams, turintiems teisę panaudoti karinę jėgą.
2. Karo policininkai, vykdydami Karo policijos įstatyme ir kituose įstatymuose nustatytas funkcijas, prievartos priemones naudoja Karo policijos įstatymo nustatytais atvejais ir tvarka.
3. Statutas netaikomas karinių mokymų ir pratybų metu. Ginklų, sprogmenų ir specialiųjų priemonių naudojimo karinių mokymų ir pratybų tikslais tvarką nustato krašto apsaugos ministras ar jo įgaliotas asmuo.
>>> 4. Statutas netaikomas tarptautinių operacijų metu, išskyrus Statuto 18 straipsnyje nustatyta tvarka kompensuojant ar atlyginant Lietuvos Respublikos teritorijoje padarytą žalą. Tarptautinėse operacijose dalyvaujantys Lietuvos Respublikos kariniai vienetai ar kariai, kurių operacinis vadovavimas ir valdymas perduotas kitų valstybių, Jungtinių Tautų, Šiaurės Atlanto sutarties organizacijos ar Europos Sąjungos institucijoms (toliau – tarptautinės institucijos), karinę jėgą naudoja vadovaudamiesi tarptautinių institucijų patvirtintomis kovos veiksmų taisyklėmis. Krašto apsaugos ministras ar jo įgaliotas Lietuvos kariuomenės vadas, atsižvelgdami į tarptautinį operacijos mandatą, Lietuvos Respublikos prisiimtus įsipareigojimus pagal tarptautines sutartis, įvertinę tarptautinėse operacijose dalyvaujančių Lietuvos Respublikos karinių vienetų ar karių uždavinius ir tarptautinių institucijų patvirtintas kovos veiksmų taisykles, gali nustatyti karinės jėgos naudojimo išimtis ir (ar) apribojimus.
II SKYRIUS
KARINĖS JĖGOS NAUDOJIMO TVARKA
PIRMASIS SKIRSNIS
BENDRIEJI KARINĖS JĖGOS NAUDOJIMO PRINCIPAI IR REIKALAVIMAI

### 8839762ddfd7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karinės jėgos naudojimo statuto patvirtinimo įstatymas

---

## Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
4 straipsnis. Specialiosios tikslinės dotacijos valstybinėms (valstybės perduotoms savivaldybėms) funkcijoms atlikti ir mokinio krepšeliui finansuoti naudojimas
1. Nustatyti, kad vykdant savivaldybių biudžetus nepanaudotos specialiosios tikslinės dotacijos valstybinėms (valstybės perduotoms savivaldybėms) funkcijoms atlikti ketvirtąjį ketvirtį naudojamos tik savivaldybių biudžetų įsiskolinimams dengti, o nepanaudotos specialiosios tikslinės dotacijos mokinio krepšeliui finansuoti – tik mokymo reikmių įsiskolinimams dengti, įvykdžius ugdymo planą.
2. Įpareigoti savivaldybes atsiskaityti:
1) atitinkamoms valstybines (valstybės perduotas savivaldybėms) funkcijas kuruojančioms institucijoms už jų kuruojamų funkcijų atlikimą pagal šių institucijų patvirtintus atsiskaitymo tvarkos aprašus;
>>> 2) Švietimo ir mokslo ministerijai už savarankiškosios savivaldybių funkcijos – organizuoti vaikų, jaunimo ir suaugusiųjų bendrąjį lavinimą – dalies (mokinio krepšelis) atlikimą pagal šios ministerijos patvirtintą atsiskaitymo tvarkos aprašą.
3. Savivaldybės 5 procentus mokinio krepšeliui skirtų lėšų savo nustatyta tvarka naudoja:
1) pedagoginei ir psichologinei pagalbai organizuoti;
2) brandos egzaminams organizuoti ir vykdyti;
3) bendrąjį lavinimą teikiančių mokyklų išorės auditui organizuoti;
4) profesinės linkmės moduliams neformaliojo švietimo mokyklose finansuoti;
5) pedagoginių darbuotojų tarifinių atlygių koeficientų skirtumams išlyginti bendrąjį lavinimą ir priešmokyklinį ugdymą teikiančiose mokyklose;
6) bendrojo lavinimo ir priešmokyklinio ugdymo paslaugų prieinamumui užtikrinti;
7) neformaliajam švietimui, papildančiam bendrąsias pradinio, pagrindinio ir vidurinio ugdymo programas.

### 31a1e03a37fb
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
74 straipsnis
>>> ¶1 Respublikos Prezidentą, Konstitucinio Teismo pirmininką ir teisėjus, Aukščiausiojo Teismo pirmininką ir teisėjus, Apeliacinio teismo pirmininką ir teisėjus, Seimo narius, šiurkščiai pažeidusius Konstituciją arba sulaužiusius priesaiką, taip pat paaiškėjus, jog padarytas nusikaltimas, Seimas 3/5 visų narių balsų dauguma gali pašalinti iš užimamų pareigų ar panaikinti Seimo nario mandatą. Tai atliekama apkaltos proceso tvarka, kurią nustato Seimo statutas.
¶2 Asmuo, kurį Seimas už šiurkštų Konstitucijos pažeidimą arba priesaikos sulaužymą apkaltos proceso tvarka pašalino iš užimamų pareigų ar panaikino jo Seimo nario mandatą, gali užimti Konstitucijoje nurodytas pareigas, kurių ėjimo pradžia pagal Konstituciją yra susieta su Konstitucijoje numatytos priesaikos davimu, kai nuo Seimo sprendimo, kuriuo jis buvo pašalintas iš užimamų pareigų ar panaikintas jo Seimo nario mandatas, yra praėję ne mažiau kaip dešimt metų.

### 2ebf31054fe6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
39 straipsnis. Akušerių formalios kvalifikacijos įrodymų pripažinimo tvarka
1. Šio įstatymo 3 priedo 3.5.2 papunktyje nurodyti akušerių formalios kvalifikacijos įrodymai automatiškai pripažįstami pagal šio įstatymo 18 straipsnį.
2. Akušerių formalios kvalifikacijos įrodymas automatiškai pripažįstamas, jeigu asmuo atitinka tokius kriterijus:
1) baigė nuolatinės studijų formos ne trumpesnį kaip trejų metų trukmės akušerių rengimą, kuris papildomai gali būti išreikštas lygiaverčiais ECTS kreditais ir kurį sudaro ne mažiau kaip 4 600 valandų teorinio ir praktinio rengimo, kuriame tiesioginė klinikinė praktika sudaro bent trečdalį;
2) baigė nuolatinės studijų formos ne trumpesnį kaip dvejų metų arba 3 600 valandų trukmės akušerių rengimą, kuris papildomai gali būti išreikštas lygiaverčiais ECTS kreditais, ir jį leidžiama pradėti turint šio įstatymo 3 priedo 3.2.2 papunktyje nurodytą bendrosios praktikos slaugytojų formalios kvalifikacijos įrodymą;
3) baigė nuolatinės studijų formos ne trumpesnį kaip 18 mėnesių arba 3 000 valandų trukmės akušerių rengimą, kuris papildomai gali būti išreikštas lygiaverčiais ECTS kreditais, ir jį leidžiama pradėti turint šio įstatymo 3 priedo 3.2.2 papunktyje nurodytą bendrosios praktikos slaugytojo formalios kvalifikacijos įrodymą ir vienų metų profesinę praktiką, kurią patvirtina pažymėjimas, išduotas vadovaujantis šio straipsnio 3 dalies nuostatomis.
3. Šio straipsnio 2 dalies 3 punkte nurodytą pažymėjimą išduoda kilmės valstybės narės kompetentingos institucijos. Pažymėjimas patvirtina, kad jo turėtojas, įgijęs formalią akušerio kvalifikaciją, atitinkamą laikotarpį tinkamai užsiėmė akušerio veikla kompetentingos institucijos patvirtintoje ligoninėje arba sveikatos priežiūros įstaigoje.

### x688fd39a89a
Tool says: a time limit has passed.
Details: terminas 1990-10-03 ankstesnis už priėmimo datą 2008-04-03 | limit: 1990-10-03, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x06f046427c4
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### xce86c312a3c
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x63b0f4c9911
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2007-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
5 straipsnis. 17 straipsnio pakeitimas
¶1 Pakeisti 17 straipsnį ir jį išdėstyti taip:
¶2 „17 straipsnis. Asmenys, turintys teisę gauti pensijos priemoką
>>> ¶3 Socialinio draudimo senatvės pensijų, išskyrus išankstines senatvės pensijas, gavėjai, socialinio draudimo negalios, netekto darbingumo, invalidumo pensijų gavėjai, atitinkamai netekę 60 procentų ar daugiau dalyvumo, iki 2023 m. gruodžio 31 d. pripažinti netekusiais 60 procentų ar daugiau darbingumo arba iki 2005 m. birželio 30 d. pripažinti I ar II grupės invalidais, senatvės pensijos amžių sukakę socialinio draudimo negalios pensijos gavėjai, netekę 45–55 procentų dalyvumo, senatvės pensijos amžių sukakę socialinio draudimo netekto darbingumo, invalidumo pensijų gavėjai, atitinkamai iki 2023 m. gruodžio 31 d. netekę 45–55 procentų darbingumo arba iki 2005 m. birželio 30 d. pripažinti III grupės invalidais, jeigu jų gaunamų socialinio draudimo pensijų (išskyrus socialinio draudimo našlių pensiją), kompensacijų už ypatingas darbo sąlygas, valstybinių pensijų, valstybinių signataro rentų, valstybinių signataro našlių ir našlaičių rentų, rentų buvusiems sportininkams, kompensacinių išmokų profesionaliojo scenos meno įstaigų kūrybiniams darbuotojams ir kitų periodinių pensinio pobūdžio išmokų, mokamų iš Valstybinio socialinio draudimo fondo biudžeto ar valstybės biudžeto lėšų, pagal Pensijų kaupimo įstatymą ir Papildomo savanoriško pensijų kaupimo įstatymą gaunamų pensijų išmokų (išskyrus vienkartines pensijų išmokas), užsienio valstybių pensijų, Europos Sąjungos institucijų mokamų pensijų (toliau kartu – pensijos) suma per mėnesį yra mažesnė negu Lietuvos Respublikos socialinės apsaugos išmokų atskaitos rodiklių ir bazinio bausmių ir nuobaudų dydžio nustatymo įstatymo nustatyta tvarka apskaičiuotas minimalių vartojimo poreikių dydis (toliau – MVPD), turi teisę gauti pensijos priemoką. Pensijos priemoka skiriama ir mokama, jeigu šiame straipsnyje nurodyti asmenys gyvena Lietuvos Respublikoje ir yra deklaravę gyvenamąją vietą arba įtraukti į gyvenamosios vietos nedeklaravusių asmenų apskaitą Gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka.“

### x65f7a56dcf2
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2026-06-25 | limit: 2023-12-31, adopted: 2026-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x2a3637adb10
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2026-06-25 | limit: 2005-06-30, adopted: 2026-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x925f4d9f18f
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2026-06-25 | limit: 2023-12-31, adopted: 2026-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x82e1b4f19e4
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2026-06-25 | limit: 2005-06-30, adopted: 2026-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
16 straipsnis. Specialiosios žemės naudojimo sąlygos karinio aerodromo ir civilinio aerodromo apsaugos zonose
1. Nesuderinus su viešąja įstaiga Transporto kompetencijų agentūra (toliau – Transporto kompetencijų agentūra) ir (ar) Lietuvos kariuomenės vadu Vyriausybės patvirtintame Aviacijai galinčių kliudyti statinių statybos, rekonstravimo, įrenginių įrengimo ir želdinių sodinimo (įveisimo) derinimo tvarkos apraše nustatyta tvarka, toliau nurodytose aerodromo apsaugos zonose draudžiama:
1) apsaugos zonose A ir B – statyti ir (ar) rekonstruoti statinius ir įrengti įrenginius, nepriklausomai nuo jų aukščio;
2) apsaugos zonoje C – statyti ir (ar) rekonstruoti statinius ir įrengti įrenginius, kurių aukštis aerodromo žemiausio KTT slenksčio altitudės atžvilgiu yra 20 metrų ir didesnis;
3) apsaugos zonoje D – statyti ir (ar) rekonstruoti statinius ir įrengti įrenginius, kurių aukštis aerodromo žemiausio KTT slenksčio altitudės atžvilgiu yra 45 metrai ir didesnis;
4) apsaugos zonoje E – statyti ir (ar) rekonstruoti statinius ir įrengti įrenginius, kurių aukštis aerodromo žemiausio KTT slenksčio altitudės atžvilgiu yra 100 metrų ir didesnis;
5) apsaugos zonose A, B ir C – sodinti želdinius, įveisti miškus, parkus, medelynus, pramoninius sodus;
6) apsaugos zonose A, B, C, D ir E – tiesti elektros tinklus ir (ar) elektroninių ryšių infrastruktūros linijas (išskyrus požemines), statyti statinius ir įrengti įrenginius, kurie skleidžia radijo ir elektromagnetines bangas, spinduliuoja ar atspindi šviesą, keldami pavojų orlaivių skrydžių saugai, ir gali turėti neigiamą įtaką aviacijos ryšių, navigacijos ir stebėjimo sistemų veiklai, taip pat dėl kurių veiklos blogėja matomumas, statyti ar rekonstruoti fermas, sąvartynus ir kitus statinius, apie kuriuos telksis paukščiai ir laukiniai gyvūnai.
>>> 2. Transporto kompetencijų agentūra nepritaria projektui, želdyno kūrimo ir (ar) tvarkymo projektui (šiame įstatyme sąvoka „projektas“ savo turiniu apima sąvokas „teritorijų planavimo dokumentas“, „statinio projektas“, „įrenginio projektas“, „želdyno ir (ar) tvarkymo projektas“ ir vartojama atitinkamo dokumento, kuris turi būti pateiktas šiame įstatyme nurodytų institucijų pritarimui gauti, apibūdinimui) ar numatomai veiklai civilinių ir karinių, naudojamų civilinių orlaivių skrydžiams, aerodromų apsaugos zonose, jeigu šio straipsnio 1 dalyje nurodyti darbai trukdys skrydžių saugai, Lietuvos kariuomenės vadas nepritaria projektui ar numatomai veiklai karinio aerodromo apsaugos zonose, jeigu šie darbai kels grėsmę karinės aviacijos saugumui.
ANTRASIS SKIRSNIS
KELIŲ APSAUGOS ZONOS IR JOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 8805b1a1c9a1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. Nuosavybės teisių į miesto žemę atkūrimo sąlygos ir tvarka
1. Nuosavybės teisės atkuriamos į savininko turėtą žemę, bet ne didesnio kaip 150 ha ploto, įskaitant miškus ir vandens telkinius.
>>> 2. Nuosavybės teisės į žemę, iki 1995 m. birželio 1 d. buvusią miestams nustatyta tvarka priskirtose teritorijose, atkuriamos:
1) grąžinant natūra laisvą (neužstatytą) žemę turėtoje vietoje piliečiui ar piliečiams bendrosios nuosavybės teise, taip pat piliečiui, nuosavybės teise turinčiam pastatu […]
2) perduodant neatlygintinai nuosavybėn piliečiams, turintiems nuosavybės teise gyvenamuosius namus ar kitus pastatus ne jų nuosavybės teise turėtoje žemėje, jų naudojamą […]
3) perduodant neatlygintinai nuosavybėn piliečiui vieną naują Vyriausybės nustatyta tvarka įrengtą arba neįrengtą žemės sklypą, Vyriausybei patvirtinus jo dydį tame miest […]
3. Piliečiams neatlygintinai perduodamo nuosavybėn naujo žemės sklypo, esančio miesto teritorijai priskirtoje žemėje, dydį kiekviename mieste tvirtina Vyriausybė miesto,  […]
4. Jeigu piliečio turėtas žemės sklypas buvo ne mažiau kaip 0,04 ha didesnis už dabar jo naudojamą žemės sklypą, jam pagal galimybę papildomai perduodamas neatlygintinai  […]
5. Jeigu piliečiui sugrąžintas ar perduodamas neatlygintinai nuosavybėn žemės sklypo plotas miesto teritorijai priskirtoje žemėje yra mažesnis už žemės sklypo plotą, į ku […]
6. Nuosavybės teisės į Vilniaus, Kauno, Klaipėdos, Šiaulių, Panevėžio, Alytaus, Marijampolės, Druskininkų, Palangos ir Birštono miestų savivaldybių teritorijose esančią ž […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2001 04 02, Žin., 2001, Nr. 29-938 (2001 04 04)

### x69bd711cc27
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
26^1 straipsnis. Valstybinės ligonių kasos sutartys su ūkio subjektais dėl medicinos priemonių, būtinų apdraustųjų sveikatos priežiūrai namuose užtikrinti, nuomos išlaidų apmokėjimo
1. Sutartys dėl medicinos priemonių, įrašytų į šio Įstatymo 12^2 straipsnio 2 dalyje nurodytą sąrašą, nuomos išlaidų apmokėjimo sudaromos tarp Valstybinės ligonių kasos ir to pageidaujančių ūkio subjektų, atitinkančių šio straipsnio 2 dalyje nurodytas sąlygas.
2. Valstybinė ligonių kasa sudaro šio straipsnio 1 dalyje nurodytas sutartis su ūkio subjektu, jeigu šis užtikrina įrašytos į šio Įstatymo 12^2 straipsnio 2 dalyje nurodytą sąrašą medicinos priemonės tiekimą į Lietuvos Respublikos rinką, garantinį aptarnavimą, nuolatinę priežiūrą ir keičiamųjų dalių tiekimą.
3. Valstybinės ligonių kasos sutartys su ūkio subjektais dėl medicinos priemonių, būtinų apdraustųjų sveikatos priežiūrai namuose užtikrinti, nuomos išlaidų apmokėjimo sudaromos vadovaujantis šiuo Įstatymu, sveikatos apsaugos ministro nustatyta tvarka ir laikantis skaidrumo, nediskriminavimo bei vienodo vertinimo principų.
>>> 4. Šio straipsnio 1 dalyje nurodytų sutarčių sudarymo tvarkos aprašą tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones. Sveikatos apsaugos ministras tvirtina standartines šio straipsnio 1 dalyje nurodytų sutarčių sąlygas (išskyrus sutarčių priedus, kuriuose nustatomas ūkio subjekto tiekiamų į rinką medicinos priemonių sąrašas). Ne vėliau kaip kitą darbo dieną po patvirtinimo dienos šios sąlygos paskelbiamos Sveikatos apsaugos ministerijos interneto svetainėje. Standartinėse šio straipsnio 1 dalyje nurodytų sutarčių sąlygose nurodomos esminės sutarties sąlygos: sutarties šalių teisės ir pareigos, kainodaros taisyklės, atsiskaitymų tvarka, sutarties šalių atsakomybė, ginčų sprendimo tvarka, sutarties nutraukimo tvarka, sutarties galiojimas, papildymas ar sustabdymas.

### 48d12dd3008d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos vienkartinės išmokos pasiskiepijus vakcina nuo COVID-19 ligos (koronaviruso infekcijos) įstatymas
Citing article, whole:
3 straipsnis. Teisė į vienkartinę išmoką
1. Teisę į vienkartinę išmoką turi asmuo, kuris:
>>> 1) iki 2021 m. rugsėjo 1 d. nebuvo pasiskiepijęs nė viena Lietuvos Respublikos Vyriausybės nutarime dėl valstybės lygio ekstremaliosios situacijos ir (ar) karantino visoje Lietuvos Respublikos teritorijoje paskelbimo nurodytos vakcinos nuo COVID-19 ligos (koronaviruso infekcijos) (toliau – vakcina) doze ir iki 2021 m. lapkričio 30 d. pasiskiepijo:
a) dviem vakcinos dozėmis, kai valstybės, kurioje jis pasiskiepijo, kompetentingos institucijos patvirtintą skiepijimo schemą (toliau – skiepijimo schema) sudaro dvi vakcinos dozės;
b) viena vakcinos doze, kai skiepijimo schemą sudaro viena vakcinos dozė;
c) bent viena vakcinos doze, kai jis yra COVID-19 liga (koronaviruso infekcija) persirgęs asmuo ir šios ligos diagnozė jam buvo patvirtinta SARS-CoV-2 PGR tyrimo metodu (toliau – COVID-19 liga (koronaviruso infekcija) persirgęs asmuo), arba
2) iki 2022 m. kovo 31 d. yra pasiskiepijęs:
a) trečia vakcinos doze, kai skiepijimo schemą sudaro dvi vakcinos dozės;
b) antra vakcinos doze, kai skiepijimo schemą sudaro viena vakcinos dozė;
c) bent antra vakcinos doze, kai jis yra COVID-19 liga (koronaviruso infekcija) persirgęs asmuo, arba
>>> 3) iki 2021 m. rugsėjo 1 d. nebuvo pasiskiepijęs nė viena vakcinos doze ir iki 2021 m. lapkričio 30 d. nepasiskiepijo bent viena vakcinos doze, nes jis yra COVID-19 liga (koronaviruso infekcija) persirgęs asmuo ir nuo COVID-19 ligos (koronaviruso infekcijos) diagnozės jam patvirtinimo SARS-CoV-2 PGR tyrimo metodu iki 2021 m. lapkričio 30 d. nebuvo suėję 150 dienų, tačiau nuo 2021 m. gruodžio 1 d. iki 2022 m. kovo 31 d. pasiskiepijo bent viena vakcinos doze ir
4) buvo (bus) sukakęs 75 ir daugiau metų:
a) 2021 m. lapkričio 30 d., jeigu asmuo pasiskiepijo šios dalies 1 ar 3 punkte nustatyta tvarka;
b) 2022 m. kovo 31 d., jeigu asmuo pasiskiepijo šios dalies 2 punkte nustatyta tvarka.
2. Asmuo turi teisę gauti tik vieną vienkartinę išmoką.

### x9db048eed61
Tool says: a time limit has passed.
Details: terminas 2021-09-01 ankstesnis už priėmimo datą 2021-10-12 | limit: 2021-09-01, adopted: 2021-10-12
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinės išmokos pasiskiepijus vakcina nuo COVID-19 ligos (koronaviruso infekcijos) įstatymas

### x9b4fef60110
Tool says: a time limit has passed.
Details: terminas 2021-09-01 ankstesnis už priėmimo datą 2021-10-12 | limit: 2021-09-01, adopted: 2021-10-12
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinės išmokos pasiskiepijus vakcina nuo COVID-19 ligos (koronaviruso infekcijos) įstatymas

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
135 straipsnis. Specialiosios žemės naudojimo sąlygos teritorijose, kuriose, atsižvelgiant į nacionalinio saugumo reikalavimus, taikomi ūkinės ir (ar) kitokios veiklos apribojimai
1. Teritorijose, kuriose, atsižvelgiant į nacionalinio saugumo reikalavimus, taikomi ūkinės ir (ar) kitokios veiklos apribojimai, draudžiama:
1) 100 m atstumu į abi puses nuo kelio briaunų prie valstybinės reikšmės magistralinių ir krašto kelių kirsti želdinius ne miško žemėje, išskyrus žuvusius, ligų ir kenkėjų pažeistus, pavojų eismo saugumui ir elektros linijoms keliančius medžius, ir vykdyti plynuosius pagrindinius miško kirtimus. Vykdant atrankinius ir atvejinius pagrindinius miško kirtimus, paskutinis kirtimų atvejis vykdomas, kai kertamoje biržėje atkurto miško medžių vidutinis aukštis yra ne mažesnis kaip 2,5 m;
2) 20 km atstumu į Lietuvos Respublikos teritorijos gilumą nuo valstybės sienos su Rusijos Federacija ir su Baltarusijos Respublika vykdyti plynuosius pagrindinius miško kirtimus didesnėse kaip 1,5 ha biržėse. Nauja plynųjų pagrindinių miško kirtimų biržė šalia anksčiau plynaisiais kirtimais (plynaisiais pagrindiniais, plynaisiais sanitariniais ir specialiaisiais miško kirtimais) iškirstos biržės turi būti šliejama laikantis aplinkos ministro tvirtinamų miško kirtimų taisyklių reikalavimų, kai anksčiau iškirstoje biržėje atkurto miško medžių vidutinis aukštis yra ne mažesnis kaip 2,5 m;
3) 100 m atstumu nuo miestų ir miestelių teritorijų ribų vykdyti plynuosius pagrindinius miško kirtimus. Vykdant atrankinius ir atvejinius pagrindinius miško kirtimus, paskutinis kirtimų atvejis vykdomas, kai kertamoje biržėje atkurto miško medžių vidutinis aukštis yra ne mažesnis kaip 2,5 m.
2. Teritorijose, kuriose, atsižvelgiant į nacionalinio saugumo reikalavimus, taikomi ūkinės ir (ar) kitokios veiklos apribojimai, Vyriausybės nustatyta tvarka negavus Lietuvos kariuomenės vado ir kitų nacionalinį saugumą užtikrinančių institucijų pritarimo (derinimo) projektui, draudžiama statyti, rekonstruoti ar įrengti vėjo elektrines.
>>> 3. Lietuvos kariuomenės vadas nepritaria projektui, jeigu planuojamos statyti vėjo elektrinės nurodytose statybos vietose kliudys stebėti, kontroliuoti ir ginti oro erdvę, kitos nacionalinį saugumą užtikrinančios institucijos – jeigu planuojamos statyti vėjo elektrinės nurodytose statybos vietose kliudys atlikti tiesiogines jų funkcijas, susijusias su nacionalinio saugumo užtikrinimu. Vėjo elektrinių statybos vietų su Lietuvos kariuomenės vadu ir kitomis nacionalinį saugumą užtikrinančiomis institucijomis derinimo sąlygos nustatomos Atsinaujinančių išteklių energetikos įstatyme.
TREČIASIS SKIRSNIS
VALSTYBĖS SIENOS APSAUGOS OBJEKTŲ IR ĮRENGINIŲ APSAUGOS ZONOS IR JOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 659e0e254e47
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatymas
Citing article, whole:
14 straipsnis. Tabako gaminių, su tabako gaminiais susijusių gaminių, neapdoroto tabako pardavimo, įsigijimo, laikymo ir gabenimo reikalavimai
>>> 1. Lietuvos Respublikoje draudžiama parduoti, laikyti tabako gaminius, su tabako gaminiais susijusius gaminius neturint licencijos verstis tabako gaminių, su tabako gaminiais susijusių gaminių gamyba, didmenine ar mažmenine prekyba tabako gaminiais ar su tabako gaminiais susijusiais gaminiais, verstis neapdoroto tabako didmenine prekyba, išskyrus šio straipsnio [[2 dalyje]] nustatytus atvejus.
2. Šio straipsnio 1 dalyje nustatytas reikalavimas turėti licenciją arba licencijos verstis tabako gaminių, neapdoroto tabako ar su tabako gaminiais susijusių gaminių gamyba, didmenine ar mažmenine prekyba kopiją netaikomas, kai neapdorotą tabaką, tabako gaminius, neapdoroto tabako ar su tabako gaminiais susijusius gaminius, turėdami privalomus juridinę galią turinčius tabako gaminių, neapdoroto tabako ar su tabako gaminiais susijusių gaminių įsigijimą patvirtinančius dokumentus arba gabenimo dokumentus, laiko ir gabena transportavimo paslaugas teikiantys asmenys, užsienio juridiniai asmenys ar jų filialai, gabenantys, įvežantys, importuojantys neapdorotą tabaką, tabako gaminius ar su tabako gaminiais susijusius gaminius tranzitu arba pristatantys neapdorotą tabaką savo filialams ir atstovybėms ar kitoms susijusių ūkio subjektų grupės įmonėms Lietuvos Respublikoje, arba išvežantys neapdorotą tabaką, tabako gaminius ar su tabako gaminiais susijusius gaminius iš Lietuvos Respublikos, taip pat užsienio valstybių diplomatinės atstovybės, konsulinės įstaigos bei tarptautinių organizacijų atstovybės, akredituotos Lietuvos Respublikos užsienio reikalų ministerijoje.
3. Lietuvos Respublikoje draudžiama juridiniams asmenims ir užsienio juridinių asmenų filialams parduoti, laikyti, gabenti neapdorotą tabaką, tabako gaminius, su tabako gaminiais susijusius gaminius, taip pat importuoti į Lietuvos Respubliką neapdorotą tabaką, tabako gaminius, su tabako gaminiais susijusius gaminius:
1) be tabako gaminių, su tabako gaminiais susijusių gaminių, neapdoroto tabako įsigijimą arba gabenimą patvirtinančių juridinę galią turinčių dokumentų;
2) jeigu tie gaminiai ar neapdorotas tabakas yra falsifikuoti;
3) jeigu tie gaminiai ar neapdorotas tabakas yra kontrabandiniai;
4) be Lietuvos Respublikos Vyriausybės įgaliotos institucijos nustatyto pavyzdžio specialių ženklų – banderolių, išskyrus atvejus, kai vadovaujantis Lietuvos Respublikos akcizų įstatymu ir kitais teisės aktais tabako gaminių specialūs ženklai – banderolės nėra privalomos;
5) jeigu dervų, nikotino ar anglies monoksido kiekis cigaretėse viršija šio Įstatymo 4 straipsnio 2 dalyje nustatytus kiekius;
6) jeigu tabako gaminių, su tabako gaminiais susijusių gaminių ženklinimas neatitinka šiame Įstatyme ir kituose teisės aktuose nustatytų tabako gaminių, su tabako gaminiais susijusių gaminių ženklinimo reikalavimų;
7) jeigu tabako gaminių gamintojų pagamintų ir tabako gaminių importuotojų importuotų tabako gaminių atitiktis nustatytiems reikalavimams nepatvirtinta šio Įstatymo 5 straipsnyje nurodytais dokumentais ir tvarka;
8) neturint tabako gaminių, su tabako gaminiais susijusių gaminių, neapdoroto tabako pardavimo ir (ar) laikymo vietoje arba jų gabenimo metu juridinę galią turinčių privalomų tų gaminių įsigijimą arba gabenimą patvirtinančių dokumentų egzemplioriaus.
4. Fiziniams asmenims draudžiama Lietuvos Respublikoje įsigyti tabako gaminius, su tabako gaminiais susijusius gaminius, teisės aktų nustatyta tvarka nepaženklintus specialiais ženklais – banderolėmis. Tabako gaminių, su tabako gaminiais susijusių gaminių laikymo ir gabenimo tvarką, taikomą fiziniams asmenims, nustato Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija.
5. Be to, Lietuvos Respublikoje draudžiama parduoti:
1) cigaretes, cigariles, papirosus vienetais;
2) cigaretes, jeigu jų yra mažiau negu 20 vienetų viename vienetiniame pakelyje;
3) tabako gaminius, su tabako gaminiais susijusius gaminius asmenims iki 18 metų. Kai kyla abejonių, kad asmuo yra jaunesnis negu 18 metų, tabako gaminių, su tabako gaminiais susijusių gaminių pardavėjai privalo iš perkančio tabako gaminius, su tabako gaminiais susijusius gaminius asmens reikalauti pateikti asmens amžių liudijantį dokumentą. Jeigu toks asmuo nepateikia amžių liudijančio dokumento, tabako gaminių, su tabako gaminiais susijusių gaminių pardavėjai privalo atsisakyti parduoti jam tabako gaminius ar su tabako gaminiais susijusius gaminius.
6. Draudžiama nupirkti ar kitaip perduoti tabako gaminius, su tabako gaminiais susijusius gaminius asmenims iki 18 metų.
7. Turgavietes administruojantys fiziniai asmenys, Lietuvos Respublikoje įsteigtų juridinių asmenų vadovai, užsienio juridinių asmenų ar jų filialų vadovai arba jų įgalioti asmenys turi vykdyti jų administruojamų turgaviečių stebėseną (imtis visų teisinių ir organizacinių priemonių), siekdami, kad jų administruojamoje turgavietėje nebūtų prekiaujama tabako gaminiais, su tabako gaminiais susijusiais gaminiais ir (ar) jie nebūtų gabenami, laikomi neturint licencijos verstis mažmenine prekyba tabako gaminiais, su tabako gaminiais susijusiais gaminiais. Turgavietes administruojantys fiziniai asmenys, Lietuvos Respublikoje įsteigtų juridinių asmenų vadovai, užsienio juridinių asmenų ar jų filialų vadovai arba jų įgalioti asmenys, pastebėję arba įtarę, kad jų administruojamoje turgavietėje Lietuvos Respublikoje įsteigtas juridinis asmuo, užsienio juridinis asmuo ar jo filialas arba fizinis asmuo prekiauja tabako gaminiais, su tabako gaminiais susijusiais gaminiais ir (ar) juos gabena, laiko, neturėdamas licencijos verstis mažmenine prekyba tabako gaminiais, su tabako gaminiais susijusiais gaminiais, privalo nedelsdami, bet ne vėliau kaip tą pačią administruojamos turgavietės darbo dieną, pranešti apie tai policijai.

### 44241af7d3e1
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 14 str. 1 d. siunčia į 14 str. 2 d., o 14 str. 2 d. ( tabako, tabako gaminių ir su jais susijusių gamin) siunčia atgal į 14 str. 1 d.
Reference: „2 dalyje“ at 14 str. 1 d.
The other provision (14 str. 2 d.): Šio straipsnio 1 dalyje nustatytas reikalavimas turėti licenciją arba licencijos verstis tabako gaminių, neapdoroto tabako ar su tabako gaminiais susijusių gaminių gamyba, didmenine ar mažmenine prekyba kopiją netaikomas, kai neapdorotą tabaką, tabako gaminius, neapdoroto tabako ar su tabako gaminiais susijusius gaminius, turėdami privalomus juridinę galią turinčius tabako gaminių, neapdoroto tabako ar su tabako gaminiais susijusių gaminių įsigijimą patvirtinančius dokumentus arba gabenimo dokum
Adopted / register number of the citing law: Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatymas

---

## Lietuvos Respublikos aplinkos oro apsaugos įstatymas
Citing article, whole:
24 straipsnis. Teisės aktų pripažinimas netekusiais galios
Pripažįstami netekusiais galios:
1) Atmosferos oro apsaugos įstatymas (Žin., 1981, Nr. 17-216);
2) Aukščiausiosios Tarybos Prezidiumo 1984 m. lapkričio 28 d. įsako Nr. X-4418 „Dėl pakeitimų ir papildymų kai kuriuose Lietuvos TSR įstatymų aktuose“ (Žin., 1984, Nr. 34-391) 8 punktas;
>>> 3) Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo (Žin., 1997, Nr. 118-3046; 1998, Nr. 59-1657) 1 straipsnio 9 punktas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
aplinkos oro apsaugos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2008 m. gegužės 21 d. Europos Parlamento ir Tarybos direktyva 2008/50/EB dėl aplinkos oro kokybės ir švaresnio oro Europoje (OL 2008 L 152, p. 1).
2. 2016 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/2284 dėl tam tikrų valstybėse narėse į atmosferą išmetamų teršalų kiekio mažinimo, kuria iš dalies keičiama Direktyva 2003/35/EB ir panaikinama Direktyva 2001/81/EB (OL 2016 L 344, p. 1).
Papildyta priedu:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 13 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 2, 4, 5, 7, 9, 10, 11, 18, 19, 21 ir 22 straipsnių pakeitimo ir papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 4 ir 7 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2 ir 20 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 1 ir 2 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2, 3, 4, 10 straipsnių ir priedo pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2 straipsnio pakeitimo ir 12 straipsnio pripažinimo netekusiu galios įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 10 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2, 4, 5, 7, 9, 10, 13 ir 17 straipsnių pakeitimo ir Įstatymo papildymo 5-1 straipsniu įstatymas

### xaa27af8c66a
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1999-11-04 | limit: 1990-03-11, adopted: 1999-11-04
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos oro apsaugos įstatymas

---

## Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas
Citing article, whole:
18 straipsnis. Karo prievolininkų skyrimas į aktyvųjį rezervą, atleidimas iš jo, šaukimo į mokymus, pratybas ar vykdyti tarnybos užduočių, atrankos ir skyrimo į pareigas kariniame vienete ir atleidimo iš jų tvarka
1. Išleidžiami į atsargą tikrosios karo tarnybos kariai skiriami į aktyvųjį rezervą. Į aktyvųjį rezervą tikrosios karo tarnybos karius skiria vadas (viršininkas), išleidžiantis karius į atsargą.
2. Aktyviojo rezervo kariai iš tarnybos aktyviajame rezerve karo prievolę administruojančios krašto apsaugos sistemos institucijos vadovo ar jo įgalioto asmens sprendimu atleidžiami, kai:
1) jie priimami į profesinę karo tarnybą;
2) jie priimami į savanorišką nenuolatinę karo tarnybą;
3) jis netenka Lietuvos Respublikos pilietybės arba kai jis, be Lietuvos Respublikos pilietybės, įgyja į Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 36 straipsnio 12^1 dalyje nurodytą sąrašą įtrauktų valstybių pilietybę ar paaiškėja, kad turi tokios valstybės pilietybę;
4) jie atleidžiami nuo karo prievolės;
5) patikrinus sveikatos būklę paaiškėja, kad jie netinkami tarnybai aktyviajame rezerve;
6) pasibaigia jų tarnybos aktyviajame rezerve laikotarpis.
3. Aktyviojo rezervo karių šaukimas į mokymus ir pratybas vykdomas kiekvienais metais.
>>> 4. Lietuvos kariuomenės vadas, atsižvelgdamas į krašto apsaugos ministro nustatytą į mokymus ir pratybas šaukiamų aktyviojo rezervo karių skaičių, nustato karinius vienetus, kuriuose bus vykdomi aktyviojo rezervo karių mokymai ir pratybos, ir mokymuose ir pratybose dalyvaujančių aktyviojo rezervo karių skaičių.
5. Į mokymus ir pratybas ar vykdyti tarnybos užduočių šaukiami nustatytus reikalavimus pareigoms (kario laipsnis, karinė specialybė), į kurias planuojama skirti, atitinkantys aktyviojo rezervo kariai.
6. Aktyviojo rezervo kariai, pašaukti į mokymus ir pratybas ar vykdyti tarnybos užduočių, tarnybos laikotarpiu karinio vieneto vado (viršininko) skiriami į pareigas kariniame vienete ir pasibaigus tarnybos laikotarpiui atleidžiami iš jų.
7. Aktyviojo rezervo kariai atleidžiami iš pareigų kariniame vienete nepasibaigus tarnybos aktyviajame rezerve laikotarpiui, kai:
1) atsiranda šio straipsnio 2 dalyje nustatytos aplinkybės;
2) atsiranda šio įstatymo 10 straipsnio 1 dalies 4–15 punktuose nustatytos aplinkybės;
3) sutrinka jų sveikata ir sveikatos sutrikimas gali nesibaigti iki mokymų, pratybų ar tarnybos užduočių vykdymo laikotarpio pabaigos.
8. Karo prievolininkų skyrimo į tarnybą aktyviajame rezerve, atleidimo iš jos, aktyviojo rezervo karių šaukimo į mokymus ir pratybas ar vykdyti tarnybos užduočių tvarką, taip pat pašauktų aktyviojo rezervo karių skyrimo į pareigas kariniame vienete ir atleidimo iš jų tvarką nustato krašto apsaugos ministras.

### 7e49cd90dc29
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas

---

## Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
10 straipsnis. Valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų skolinimosi limitai
>>> ¶1 2016 metais valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos gali pasirašyti paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus, suteikiančius teisę skolintis ne daugiau kaip 3 000 tūkst. eurų, kurie būtų skirti valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų bendrabučių atnaujinimui pagal patvirtintas programas ir kitoms reikmėms finansuoti. 2016 metais valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų pasiskolintų (išimtų) lėšų pagal 2016 ir ankstesniais metais pasirašytas paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus limitas – 3 000 tūkst. eurų. Švietimo ir mokslo ministerija paskirsto šiame straipsnyje nurodytus skolinimosi limitus valstybinėms aukštosioms mokykloms ir valstybinėms profesinio mokymo įstaigoms jos nustatyta tvarka. Valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos už prisiimtus skolinius įsipareigojimus atsiskaito Švietimo ir mokslo ministerijai jos nustatyta tvarka.

### f06d2a5a8eb9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

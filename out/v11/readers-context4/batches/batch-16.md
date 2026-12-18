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

## Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Teisė gauti vaiko priežiūros išmoką
>>> 1. Teisę gauti vaiko priežiūros išmoką turi vienas iš tėvų (įtėvių) ar globėjas, ar šio straipsnio [[6 dalyje]] nustatytas sąlygas atitinkantis vienas iš vaiko senelių arba buvęs vienas iš vaiko tėvų nuolatinių globėjų (rūpintojų), išskyrus atvejus, kai šis nuolatinis globėjas (rūpintojas) buvo teismo nutartimi nušalintas nuo nuolatinio globėjo (rūpintojo) pareigų, (toliau – buvęs vienas iš vaiko tėvų nuolatinių globėjų (rūpintojų)), kuris:
1) yra apdraustas motinystės socialiniu draudimu, išskyrus atvejus, numatytus šio straipsnio 10, 11 ir 12 dalyse;
2) įstatymų nustatyta tvarka išėjęs jam suteiktų vaiko priežiūros atostogų arba vaiko priežiūros laikotarpiu, išskyrus atvejus, kai vaiko priežiūros atostogos nutraukiamos dėl grįžimo į darbą ar tarnybą, ir atvejus, numatytus šio straipsnio 10 ir 11 dalyse;
3) iki pirmosios vaiko priežiūros atostogų dienos turi ne trumpesnį kaip 12 mėnesių per paskutinius 24 mėnesius motinystės socialinio draudimo stažą, išskyrus atvejį, numatytą šio straipsnio 7 dalyje.
2. Teisę gauti vaiko priežiūros išmoką už neperleidžiamų dviejų mėnesių trukmės vaiko priežiūros atostogų, numatytų Darbo kodekso 134 straipsnio 3 dalyje, ar vaiko prieži […]
3. Vienam iš tėvų (įtėvių) ar globėjų nepasinaudojus neperleidžiamomis dviejų mėnesių trukmės vaiko priežiūros atostogomis, numatytomis Darbo kodekso 134 straipsnio 3 dal […]
4. Vaiką ne mažiau kaip du paskutinius pasirinktos vaiko priežiūros išmokos mokėjimo trukmės, iki vaikui sueis 18 arba 24 mėnesiai, mėnesius vienas auginantis vienas iš j […]
5. Laikoma, kad vaiką augina vienas iš jo tėvų (įtėvių) ar globėjų, jei Ligos ir motinystės socialinio draudimo išmokų nuostatuose nustatyta tvarka Fondo valdybos teritor […]
1) kitas iš vaiko tėvų (įtėvių) ar globėjų yra miręs ar pripažintas mirusiu;
2) kitas iš vaiko tėvų (įtėvių) ar globėjų yra pripažintas nežinia kur esančiu;
3) kitam iš vaiko tėvų (įtėvių) terminuotai ar neterminuotai yra apribota tėvų valdžia;
4) vaikui, kurio priežiūrai suteiktos vaiko priežiūros atostogos, nenustatyta tėvystė;
5) vaikas, kurio priežiūrai suteiktos vaiko priežiūros atostogos, yra atskirtas nuo vieno iš jo tėvų (įtėvių);
6) kitas iš vaiko tėvų (įtėvių) ar globėjų pripažintas neveiksniu šioje srityje;
7) vaiko gyvenamoji vieta nustatyta su vienu iš jo tėvų (įtėvių), o kitam jo tėvų (įtėvių) apribotas bendravimas su vaiku;
8) kitas iš vaiko globėjų yra atleistas arba nušalintas nuo pareigų;
9) kitas iš vaiko tėvų (įtėvių) ar globėjų atlieka laisvės atėmimo bausmę įkalinimo įstaigoje ir dėl to negali prižiūrėti vaiko;
10) kitam iš vaiko tėvų (įtėvių) ar globėjų nustatytas 75 procentų ir didesnis netekto dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 75 procentų ir didesnis netekto darbin […]
TAR pastaba. Vaiko priežiūros išmoka už Ligos ir motinystės socialinio draudimo įstatymo 22 straipsnio 4 dalyje numatytą papildomą 2 mėnesių trukmės vaiko priežiūros atos […]
11) vaiko, kurio priežiūrai suteiktos vaiko priežiūros atostogos, globėju paskirtas tik vienas asmuo.
6. Vienas iš vaiko senelių ar buvęs vienas iš vaiko tėvų nuolatinių globėjų (rūpintojų) turi teisę gauti vaiko priežiūros išmoką, išskyrus vaiko priežiūros išmoką, skiria […]
1) jis (ji) atitinka šio straipsnio 1 dalyje nustatytas sąlygas;
2) teisę gauti vaiko priežiūros išmoką tam pačiam vaikui prižiūrėti turi bent vienas iš vaiko tėvų.
7. Jeigu apdraustasis asmuo neturi reikiamo motinystės socialinio draudimo stažo, nes šio stažo skaičiavimo laikotarpiu jam buvo suteiktos vaiko priežiūros atostogos, mot […]
8. Jeigu apdraustasis asmuo, gaunantis vaiko priežiūros išmoką, įgyja teisę gauti motinystės išmoką dėl kito vaiko gimimo, globos ar įvaikinimo, jam mokamos abi šios išmo […]
9. Asmeniui, neturinčiam teisės gauti vaiko priežiūros išmokos iš Valstybinio socialinio draudimo fondo lėšų ir atitinkančiam Išmokų vaikams įstatyme nustatytas sąlygas,  […]
10. Vaiko priežiūros išmoką gaunančiam vienam iš tėvų (įtėvių) ar globėjui, ar vienam iš senelių, ar buvusiam vienam iš vaiko tėvų nuolatinių globėjų (rūpintojų), tapusia […]
11. Šio straipsnio 1 dalies 3 punkte nurodytą motinystės socialinio draudimo stažą turinčiam vienam iš tėvų (įtėvių) ar globėjui, ar vienam iš senelių, ar buvusiam vienam […]
12. Vienam iš tėvų (įtėvių) ar globėjų, gaunančiam pajamas iš sporto ar atlikėjo veiklos arba pagal autorines sutartis, kuris nėra apdraustas motinystės socialiniu draudi […]

### ac396cf0a67b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 22 str. 1 d. siunčia į 22 str. 6 d., o 22 str. 6 d. 1 p. ( ligos ir motinystės socialinio draudimo įstatymas) siunčia atgal į 22 str. 1 d.
Reference: „6 dalyje“ at 22 str. 1 d.
The other provision (22 str. 6 d. 1 p.): 1) jis (ji) atitinka šio straipsnio 1 dalyje nustatytas sąlygas;
Adopted / register number of the citing law: Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymas

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
134 straipsnis
¶1 Valstybės kontrolė prižiūri, ar teisėtai valdomas ir naudojamas valstybės turtas ir kaip vykdomas valstybės biudžetas.
>>> ¶2 Valstybės kontrolierius teikia Seimui išvadą apie metinę biudžeto įvykdymo apyskaitą.
¶3 XIII SKIRSNIS
¶4 UŽSIENIO POLITIKA IR VALSTYBĖS GYNIMAS

### 4103684834ae
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
1 straipsnis. Atleidimas nuo neatliktos laisvės atėmimo bausmės dalies
1. Nuo neatliktos laisvės atėmimo bausmės dalies atleidžiami:
1) asmenys, nuteisti iki 2 metų imtinai už nesunkius nusikaltimus;
>>> 2) asmenys, nuo 1993 m. rugpjūčio 1 d. iki 1995 m. gegužės 1 d. imtinai padarę veikas, numatytas iki 1995 m. sausio 1 d. galiojusiame Baudžiamojo kodekso 87 straipsnyje (dabar Baudžiamojo kodekso 329 straipsnis) už operacijų Rusijos valiuta taisyklių pažeidimą;
3) moterys, vyresni kaip 65 metų vyrai, I ir II grupių invalidai, taip pat nepilnamečiai, nuteisti iki 5 metų imtinai.
2. Nepilnamečiais pagal šį įstatymą laikomi asmenys, padarę nusikaltimą būdami nepilnamečiais, o vyresniais kaip 65 metų vyrais – asmenys, kuriems 65 metai sukako iki šio įstatymo įsigaliojimo dienos.

### xf3850ed69ba
Tool says: a time limit has passed.
Details: terminas 1995-05-01 ankstesnis už priėmimo datą 2000-04-11 | limit: 1995-05-01, adopted: 2000-04-11
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### xa9df4abad82
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2000-04-11 | limit: 1995-01-01, adopted: 2000-04-11
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos 2005 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
12 straipsnis. Savivaldybių skolinimosi limitai
1. Nustatyti šiuos savivaldybės skolinimosi limitus:
1) savivaldybės skola negali viršyti 35 procentų (Vilniaus miesto savivaldybės – 50 procentų, Kauno miesto savivaldybės – 50 procentų) patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų);
2) metinio savivaldybės grynojo skolinimosi suma negali viršyti 20 procentų, iš jų metinio trumpalaikio skolinimosi suma – 10 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų);
3) grąžintina tais kalendoriniais metais savivaldybės paskolų ir palūkanų bei su paskolų ėmimu susijusių įmokų suma negali viršyti 20 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų);
4) savivaldybės garantijų limitas negali viršyti 5 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų).
2. Savivaldybėms, vykdančioms investicijų projektus, finansuojamus iš Europos Sąjungos paramos lėšų, nustatomas papildomas 6 procentų skolos limitas (išskyrus Vilniaus ir Kauno miestų savivaldybes).
3. Savivaldybėms, kurių investicijų projektai įtraukti į Valstybės investicijų 2005–2007 metų programą, Vyriausybės sprendimu gali būti nustatyti didesni skolinimosi limitai, išskyrus tas savivaldybes, kurios nemažina kreditorių įsiskolinimo.
>>> 4. Į skolinimosi limitus neįskaitomos iš valstybės biudžeto suteiktos trumpalaikės paskolos (įskaitant ir trumpalaikes beprocentes paskolas, suteiktas iki 2004 m. balandžio 1 d.) laikinam pajamų trūkumui padengti.

### x1c1e9cfad45
Tool says: a time limit has passed.
Details: terminas 2004-04-01 ankstesnis už priėmimo datą 2004-11-09 | limit: 2004-04-01, adopted: 2004-11-09
Adopted / register number of the citing law: Lietuvos Respublikos 2005 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2015 metų rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
8 straipsnis. Įstatymo įsigaliojimas
Šis įstatymas įsigalioja 2015 m. sausio 1 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
valstybinio socialinio draudimo
fondo biudžeto 2015 metų rodiklių
patvirtinimo įstatymo
1 priedas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO FONDO
2015 METŲ BIUDŽETAS
Eur
1. Pajamos
3 239 469 289
1.1. Draudėjų valstybinio socialinio draudimo įmokos
2 779 193 417
1.2. Apdraustųjų valstybinio socialinio draudimo įmokos
294 458 616
1.3. Savarankiškai dirbančių asmenų valstybinio socialinio draudimo įmokos
93 138 766
1.4. Valstybinio savanoriškojo socialinio draudimo įmokos
1 441 800
1.5. Delspinigiai, palūkanos ir baudos
1 723 239
1.6. Asignavimai iš Lietuvos Respublikos valstybės biudžeto ir (ar) kitų valstybės piniginių išteklių
56 186 283
1.7. Atgautos į ankstesnių metų išlaidas iškeltos abejotinai atgautinos sumos
0
1.8. Veiklos pajamos ir iš įtraukto į Fondo apskaitą turto gaunamos pajamos
13 327 168
1.9. Iki 2012 m. gruodžio 31 d. sveikatos draudimo įmokos iš socialinio draudimo pašalpų
0
1.10. Lėšos už Europos Sąjungos institucijų pensijų sistemoje įgytas pensines teises
0
2. Išlaidos
3 394 548 310
2.1. Pensijų socialiniam draudimui
2 441 577 502
2.2. Ligos ir motinystės socialiniam draudimui
418 325 297
2.3. Nedarbo socialiniam draudimui
131 740 802
2.3.1. Nedarbo draudimo išmokoms
102 778 800
2.3.2. Užimtumo rėmimo priemonėms
28 962 002
2.3.3. Užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti ir darbo rinkos paslaugoms teikti
0
2.4. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
18 295 560
2.5. Iki 2012 m. gruodžio 31 d. lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
0
2.6. Lėšos, pervedamos į pensijų fondus
142 471 575
2.7. Neatgautinos ir abejotinai atgautinos sumos
14 481 000
2.8. Veiklos sąnaudos
227 656 574
2.8.1. Fondo administravimo įstaigų finansavimo sąnaudos
70 180 142
2.8.2. Ilgalaikio turto nusidėvėjimas ir amortizacija
5 213 160
2.8.3. Kitos Fondo veiklos sąnaudos
152 263 272
3. Einamųjų metų rezultatas
-155 079 021
Lietuvos Respublikos
Valstybinio socialinio draudimo
fondo biudžeto 2015 metų rodiklių
patvirtinimo įstatymo
2 priedas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO FONDO BIUDŽETO 2015 METŲ PINIGŲ SRAUTAI
1. Įprastinė veikla
Eur
-174 845 864
1.1. Fondo įprastinė veikla
-174 845 864
1.1.1. Pinigų įplaukos
3 198 269 606
1.1.1.1. Draudėjų valstybinio socialinio draudimo įmokos
2 743 163 642
1.1.1.1.1. Pensijų socialiniam draudimui
2 257 235 855
1.1.1.1.2. Ligos ir motinystės socialiniam draudimui
318 476 680
1.1.1.1.3. Ligos ir motinystės socialiniam draudimui, kai draudžiama motinystės, tėvystės ir motinystės (tėvystės) išmokoms
50 260
1.1.1.1.4. Nedarbo socialiniam draudimui
106 387 598
1.1.1.1.5. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
18 729 974
1.1.1.1.6. Iki 2012 m. gruodžio 31 d. sveikatos draudimui
0
1.1.1.1.7. Pensijų ir nedarbo socialiniam draudimui valstybės lėšomis
40 812 337
1.1.1.1.7.1. Pensijų socialiniam draudimui valstybės lėšomis
39 199 539
1.1.1.1.7.2. Nedarbo socialiniam draudimui valstybės lėšomis
1 612 798
1.1.1.1.8. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui valstybės lėšomis
23 063
>>> 1.1.1.1.9. Pensijų, ligos ir motinystės socialiniam draudimui, iki 2012 m. gruodžio 31 d. sveikatos draudimui valstybės lėšomis
1 447 875
1.1.1.1.9.1. Pensijų socialiniam draudimui valstybės lėšomis
1 282 125
1.1.1.1.9.2. Ligos ir motinystės socialiniam draudimui valstybės lėšomis
165 750
1.1.1.1.9.3. Iki 2012 m. gruodžio 31 d. sveikatos draudimui valstybės lėšomis
0
1.1.1.2. Apdraustųjų valstybinio socialinio draudimo įmokos
290 630 654
1.1.1.2.1. Pensijų socialiniam draudimui
290 630 654
1.1.1.2.2. Iki 2012 m. gruodžio 31 d. sveikatos draudimui
0
1.1.1.3. Savarankiškai dirbančių asmenų valstybinio socialinio draudimo įmokos
92 207 378
1.1.1.3.1. Pensijos pagrindinės ir papildomos dalių draudimui
87 523 233
1.1.1.3.2. Ligos ir motinystės socialiniam draudimui, kai draudžiama motinystės, tėvystės ir motinystės (tėvystės) išmokoms
4 684 145
1.1.1.4. Valstybinio savanoriškojo socialinio draudimo įmokos
1 441 800
1.1.1.5. Delspinigiai, palūkanos ir baudos
1 378 591
1.1.1.6. Asignavimai iš Lietuvos Respublikos valstybės biudžeto ir (ar) kitų valstybės piniginių išteklių
56 186 283
1.1.1.7. Veiklos pajamos ir iš įtraukto į Fondo apskaitą turto gaunamos pajamų įplaukos
13 261 258
1.1.1.7.1. Fondo veiklos sąnaudų kompensavimas už surinktas ir pervestas įmokas
7 468 858
1.1.1.7.1.1. Pensijų fondai
694 459
1.1.1.7.1.2. Užimtumo fondas
139 966
1.1.1.7.1.3. Privalomojo sveikatos draudimo fondas
3 723 462
1.1.1.7.1.4. Kitos kompensavimo sumos
2 910 971
1.1.1.7.2. Kitos veiklos pajamos
5 792 400
1.1.1.8. Iki 2012 m. gruodžio 31 d. įmokų sveikatos draudimui įplaukos iš socialinio draudimo pašalpų
0
1.1.1.9. Lėšos už Europos Sąjungos institucijų pensijų sistemoje įgytas pensines teises
0
1.1.2. Pinigų išlaidos
-3 373 115 470
1.1.2.1. Pensijų socialiniam draudimui,
iš jų
-2 441 577 502
pensijų kompensavimui
-52 131 603
1.1.2.2. Ligos ir motinystės socialiniam draudimui
-418 325 297
1.1.2.3. Nedarbo socialiniam draudimui
-131 740 802
1.1.2.3.1. Nedarbo draudimo išmokoms
-102 778 800
1.1.2.3.2. Užimtumo rėmimo priemonėms
-28 962 002
1.1.2.3.3. Užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti ir darbo rinkos paslaugoms teikti
0
1.1.2.4. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
-18 295 560
1.1.2.5. Iki 2012 m. gruodžio 31 d. lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
0
1.1.2.6. Lėšos, pervedamos į pensijų fondus
-140 733 764
1.1.2.7. Fondo administravimo įstaigų finansavimas
-70 180 142
1.1.2.8. Kitos Fondo veiklos sąnaudos
-152 262 403
1.2. Kita Fondui pavesta veikla
0
1.2.1. Pinigų įplaukos
1 135 790 878
1.2.1.1. Lietuvos Respublikos valstybės biudžeto lėšos, skirtos išmokoms finansuoti
141 528 615
1.2.1.2. Sveikatos draudimo lėšos
925 110 821
2.1.1.3. Pensijų kaupimo dalyvių mokamos papildomos kaupiamosios pensijų įmokos
32 948 940
2.1.1.4. Iš Lietuvos Respublikos valstybės biudžeto lėšų už pensijų kaupimo dalyvį mokamos papildomos kaupiamosios pensijų įmokos
36 202 502
2.1.1.5. Kitos pinigų įplaukos
0
1.2.2. Pinigų išlaidos
-1 135 790 878
1.2.2.1. Lietuvos Respublikos valstybės biudžeto išmokos
-141 528 615
1.2.2.2. Lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
-925 110 821
1.2.2.3. Pervedamos pensijų kaupimo dalyvių mokamos papildomos kaupiamosios pensijų įmokos
-32 948 940
1.2.2.4. Pervedamos iš Lietuvos Respublikos valstybės biudžeto lėšų už pensijų kaupimo dalyvį mokamos papildomos kaupiamosios įmokos
-36 202 502
1.2.2.5. Kitos pinigų išlaidos
0
2. Investicinė veikla
-4 489 979
2.1. Išlaidos nematerialiajam turtui įsigyti
-3 061 863
2.2. Įplaukos, gautos pardavus nematerialųjį turtą
0
2.3. Išlaidos ilgalaikiam materialiajam turtui įsigyti
-1 994 613
2.4. Įplaukos, gautos pardavus ilgalaikį materialųjį turtą
566 497
2.5. Išlaidos akcijoms, obligacijoms, kitiems vertybiniams popieriams įsigyti
0
2.6. Įplaukos, gautos pardavus akcijas, obligacijas, kitus vertybinius popierius
0
3. Finansinė veikla
181 345 006
3.1. Gautos trumpalaikės paskolos
0
3.2. Grąžintos trumpalaikės paskolos
-50 683 503
3.3. Gautos ilgalaikės paskolos
439 227 496
3.4. Grąžintos ilgalaikės paskolos
-207 198 987
3.5. Įsipareigojimų pagal lizingo (finansinės nuomos) sutartis padengimas
0
4. Grynųjų pinigų ir jų ekvivalentų pokytis
2 009 163
5. Grynųjų pinigų ir jų ekvivalentų cirkuliacija
5.1. Metų pradžioje
48 076 923
5.2. Pokytis
2 009 163
5.3. Metų pabaigoje
50 086 086
6. Kasos apyvartos lėšos
50 086 086

### xaf4d9c82e09
Tool says: a time limit has passed.
Details: terminas 2012-12-31 ankstesnis už priėmimo datą 2014-12-09 | limit: 2012-12-31, adopted: 2014-12-09
Adopted / register number of the citing law: Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2015 metų rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
3 straipsnis. Priežiūros institucijoms priskirtų funkcijų atlikimas
1. Likviduojamos priežiūros institucijos visas įstatymų ir kitų teisės aktų joms priskirtas funkcijas atlieka iki 2011 m. gruodžio 31 d.
>>> 2. Draudimo priežiūros komisijos pirmininkas ir Vertybinių popierių komisijos pirmininkas ir šių komisijų nariai savo pareigas ir toliau eina po šio įstatymo įsigaliojimo iki 2011 m. gruodžio 31 d. Draudimo priežiūros komisijos pirmininko ir Vertybinių popierių komisijos pirmininko bei šių komisijų narių pareigybės panaikinamos, jų įgaliojimai baigiasi ir jie atleidžiami iš pareigų 2011 m. gruodžio 31 d.

### 2ce3d9b30853
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

### c7b17e4b73fd
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos draudimo priežiūros komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-28
Register: „Lietuvos Respublikos draudimo priežiūros komisija“ adopted 559 acts, the first 2004-01-08, the last 2011-12-28.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

---

## LIETUVOS RESPUBLIKOS MOKESČIŲ ADMINISTRAVIMO ĮSTATYMO NR. IX-2112 40 STRAIPSNIO PAKEITIMO IR ĮSTATYMO PAPILDYMO 42^4 STRAIPSNIU ĮSTATYMAS
Citing article, whole:
3 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus 1 straipsnio 1 ir 2 dalis ir šio straipsnio 2 dalį, įsigalioja 2023 m. sausio 1 d.
2. Centrinis mokesčių administratorius iki 2022 m. lapkričio 1 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
3. Mokesčių mokėtojai, kurių 2021 metų pajamos, kaip tai suprantama pagal Lietuvos Respublikos pelno mokesčio įstatymą, viršija 300 000 eurų ir kurie naudoja kompiuterinius kasos aparatus, kaip tai suprantama pagal teisės aktus, reglamentuojančius kasos aparatais užfiksuotų duomenų nepakeičiamumo ir tokių duomenų prieinamumo Valstybinei mokesčių inspekcijai techninių reikalavimų taikymą, Valstybinei mokesčių inspekcijai šio įstatymo 2 straipsnyje išdėstyto Lietuvos Respublikos mokesčių administravimo įstatymo 42^4 straipsnio 1 dalyje nurodytus duomenis pradeda teikti 2023 m. sausio 1 d.
4. Pridėtinės vertės mokesčio mokėtojai, kurių 2021 metų pajamos, kaip tai suprantama pagal Pelno mokesčio įstatymą, viršija 300 000 eurų (išskyrus šio straipsnio 3 dalyje nurodytus mokesčių mokėtojus), Valstybinei mokesčių inspekcijai šio įstatymo 2 straipsnyje išdėstyto Mokesčių administravimo įstatymo 42^4 straipsnio 1 dalyje nurodytus duomenis pradeda teikti 2023 m. lapkričio 1 d.
>>> 5. Mokesčių mokėtojai, kurie naudoja iki 2019 m. balandžio 30 d. išbrauktus iš Lietuvos Respublikoje leidžiamų naudoti kasos aparatų ir prekybos (paslaugų teikimo) automatų modelių sąrašo, patvirtinto Valstybinės mokesčių inspekcijos prie Lietuvos Respublikos finansų ministerijos viršininko 2003 m. balandžio 16 d. įsakymu Nr. V-137 „Dėl Lietuvos Respublikoje leidžiamų naudoti kasos aparatų ir prekybos (paslaugų teikimo) automatų modelių sąrašo bei Kasos aparatų ir prekybos (paslaugų teikimo) automatų modelių įtraukimo į šį sąrašą taisyklių patvirtinimo“, modelių kasos aparatus (išskyrus šio straipsnio 3 ir 4 dalyse nurodytus mokesčių mokėtojus), Valstybinei mokesčių inspekcijai šio įstatymo 2 straipsnyje išdėstyto Mokesčių administravimo įstatymo 42^4 straipsnio 1 dalyje nurodytus duomenis pradeda teikti 2024 m. gegužės 1 d.
6. Kiti mokesčių mokėtojai (išskyrus šio straipsnio 3, 4 ir 5 dalyse nurodytus mokesčių mokėtojus) Valstybinei mokesčių inspekcijai šio įstatymo 2 straipsnyje išdėstyto Mokesčių administravimo įstatymo 42^4 straipsnio 1 dalyje nurodytus duomenis pradeda teikti 2025 m. gegužės 1 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x90fcf1ffc6b
Tool says: a time limit has passed.
Details: terminas 2019-04-30 ankstesnis už priėmimo datą 2021-05-13 | limit: 2019-04-30, adopted: 2021-05-13
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS MOKESČIŲ ADMINISTRAVIMO ĮSTATYMO NR. IX-2112 40 STRAIPSNIO PAKEITIMO IR ĮSTATYMO PAPILDYMO 42^4 STRAIPSNIU ĮSTATYMAS

---

## Lietuvos Respublikos nacionalinio plėtros banko įstatymas
Citing article, whole:
4 straipsnis. Pavedimas vykdyti skatinamojo finansavimo veiklą ir jo panaikinimas
1. Finansų įstaigai vykdyti skatinamojo finansavimo veiklą Lietuvos Respublikos finansų ministerijos teikimu paveda Lietuvos Respublikos Vyriausybė (toliau – pavedimas vykdyti skatinamojo finansavimo veiklą).
2. Pavesti vykdyti skatinamojo finansavimo veiklą galima finansų įstaigai, kuri atitinka šio įstatymo 3 straipsnio 1 dalyje ir V skyriuje nustatytus reikalavimus. Skatinamojo finansavimo veikla vykdoma atlikus šio įstatymo 7 straipsnyje nurodytą vertinimą ar jo peržiūrą.
3. Pavedimą vykdyti skatinamojo finansavimo veiklą gavusi finansų įstaiga šią veiklą gali pradėti vykdyti tik tada, kai priežiūros institucija įrašo ją į NPB sąrašą šio įstatymo 8 straipsnyje nustatyta tvarka. NPB licencinių finansinių paslaugų teikimu turi teisę verstis tik gavęs atitinkamą licenciją.
4. Vyriausybė Finansų ministerijos teikimu panaikina pavedimą vykdyti skatinamojo finansavimo veiklą, jeigu:
1) atlikus šio įstatymo 7 straipsnyje nurodytą vertinimą ar jo peržiūrą nustatoma, kad visose valstybės veiklos srityse, kuriose buvo vykdoma skatinamojo finansavimo veikla, finansavimas rinkos sąlygomis pakankamas ir (ar) optimalus;
2) finansų įstaiga per vienus metus nuo pavedimo vykdyti skatinamojo finansavimo veiklą davimo dienos nepradėjo vykdyti šios veiklos;
>>> 3) priežiūros institucija NPB išbraukia iš NPB sąrašo šio įstatymo [[9 straipsnyje]] nustatyta tvarka;
4) yra priimtas sprendimas reorganizuoti ar likviduoti NPB;
5) NPB nebeatitinka šio įstatymo 3 straipsnio 1 dalyje ir V skyriuje nustatytų reikalavimų;
6) NPB Finansų ministerijai pateikia prašymą panaikinti pavedimą vykdyti skatinamojo finansavimo veiklą.
5. Finansų ministerija apie Vyriausybės sprendimą panaikinti pavedimą vykdyti skatinamojo finansavimo veiklą ne vėliau kaip per 3 darbo dienas nuo sprendimo priėmimo dienos praneša priežiūros institucijai, o ši šio įstatymo 9 straipsnio 1 dalyje nustatytais pagrindais išbraukia NPB iš NPB sąrašo.
6. Panaikinus pavedimą vykdyti skatinamojo finansavimo veiklą, esamų sutartinių ar kitų įsipareigojimų, susijusių su skatinamojo finansavimo veikla, vykdymas perleidžiamas kitam šio įstatymo reikalavimus atitinkančiam NPB.
III SKYRIUS
NPB TIKSLAI, UŽDAVINIAI IR FUNKCIJOS

### c8a78d0da882
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 4 str. 4 d. 3 p. siunčia į 9 str., o 9 str. 4 d. ( nacionalinio plėtros banko įstatymas) siunčia atgal į 4 str.
Reference: „9 straipsnyje“ at 4 str. 4 d. 3 p.
The other provision (9 str. 4 d.): Jeigu sprendimas išbraukti NPB iš NPB sąrašo priimamas šio straipsnio 1 dalies 2 punkte nurodytu atveju, Vyriausybė šio įstatymo 4 straipsnyje nustatyta tvarka panaikina pavedimą vykdyti skatinamojo finansavimo veiklą.
Adopted / register number of the citing law: Lietuvos Respublikos nacionalinio plėtros banko įstatymas

---

## Lietuvos Respublikos gyventojų pensinio aprūpinimo gerinimo įstatymas
Citing article, whole:
16 straipsnis.
¶1 Įskaityti į 14 straipsnio pirmojoje ir trečiojoje dalyse nurodytų asmenų, karo invalidų ir karo dalyvių, invalidų nuo vaikystės motinų (7 straipsnis) darbo metus, už kuriuos senatvės pensija didinama 1 procentu uždarbio (15 straipsnis), šiuos laikotarpius:
¶2 reabilituotų piliečių arešto laiką, bausmės atlikimo įkalinimo vietose ir buvimo tremtyje laiką – trigubai;
¶3 karinę tarnybą veikiančioje armijoje kovos veiksmų laikotarpiu, buvimą partizanų būriuose ir junginiuose – trigubai;
¶4 asmenų, išvežtų Antrojo pasaulinio karo metais priverstiniams darbams, darbo laiką bei buvimo getuose ir kitose laisvės atėmimo vietose Antrojo pasaulinio karo metais laiką – trigubai;
>>> ¶5 darbą Leningrade jo blokados laikotarpiu Antrojo pasaulinio karo metais nuo 1941 m. rugsėjo 8 d. iki 1944 m. sausio 27 d. – trigubai;
¶6 darbą, tarp jo ir laisvai samdomo personalo darbą, Antrojo pasaulinio karo metais kariniuose daliniuose ir tarnybą, išskyrus šio straipsnio antrojoje dalyje nurodytą karinę tarnybą, – dvigubai;
¶7 mokymosi aukštosiose ir specialiosiose vidurinėse mokyklose, kadrų rengimo, kvalifikacijos kėlimo ir perkvalifikavimo mokyklose ir kursuose, aspirantūroje, doktorantūroje ir klinikinėje ordinatūroje laiką nepriklausomai nuo to, ar buvo dirbta prieš pradedant mokytis;
¶8 I grupės invalido ir vaiko invalido iki 16 metų bei sukakusio 80 metų asmens priežiūros laiką;
¶9 laiką, kai nedirbanti motina prižiūrėjo mažamečius vaikus, bet ne ilgiau kaip iki tol, kol kiekvienas vaikas sukako 3 metus, iš viso ne daugiau kaip 6 metus.
¶10 16 1 straipsnis.
¶11 Nustatyti šiuos priedus prie senatvės pensijų (tarp jų ir prie minimalių pensijų), skiriamų šio įstatymo 14 straipsnio pirmojoje dalyje išvardytiems invalidams ir karo invalidams, šio įstatymo 14 straipsnio trečiojoje dalyje išvardytiems asmenims ir karo dalyviams:
¶12 a) nedirbantiems pensininkams, išlaikantiems nedarbingus šeimos narius, kurie priskiriami prie asmenų, aprūpinamų maitintojo netekimo pensija, – kiekvienam nedarbingam šeimos nariui socialinės pensijos, nustatytos atitinkamai nedarbingų asmenų kategorijai, dydžio (3 straipsnio pirmosios dalies „a“ – „c“ punktai). Šį priedą priskaičiuoti tik už tuos šeimos narius, kurie negauna socialinės ar kitokios pensijos. Esant tuo pat metu teisei į socialinę pensiją ir į priedą prie pensijos už nedarbingą šeimos narį, gavėjas turi teisę skiriamą išmoką pasirinkti;
¶13 b) vienišiems pensininkams, sukakusiems 80 metų, jų priežiūrai – socialinės pensijos dydžio.
¶14 Abu šie priedai gali būti priskaičiuojami kartu.

### x2f64f0eb859
Tool says: a time limit has passed.
Details: terminas 1944-01-27 ankstesnis už priėmimo datą 1990-07-28 | limit: 1944-01-27, adopted: 1990-07-28
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pensinio aprūpinimo gerinimo įstatymas

---

## Lietuvos Respublikos transporto priemonių savininkų ir valdytojų civilinės atsakomybės privalomojo draudimo įstatymo įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Lietuvos Respublikos transporto priemonių savininkų ir valdytojų civilinės atsakomybės draudimo biuro steigimas
>>> 1. Lietuvos Respublikos transporto priemonių savininkų ir valdytojų civilinės atsakomybės draudimo biuro (toliau – Biuras) steigiamasis susirinkimas, kurį inicijuoja Finansų ministerija, turi būti sušauktas po trijų mėnesių nuo šio įstatymo įsigaliojimo dienos, bet ne vėliau kaip iki 2001 m. lapkričio 1 d. Finansų ministerija apie šaukiamą Biuro steigiamąjį susirinkimą praneša kiekvienai draudimo įmonei, gavusiai Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdybos leidimą vykdyti transporto priemonių savininkų ir valdytojų civilinės atsakomybės privalomąjį draudimą, ne vėliau kaip prieš 15 dienų iki Biuro steigiamojo susirinkimo dienos, o apie pakartotinį Biuro susirinkimą – ne vėliau kaip prieš 10 dienų. Pranešime apie Biuro steigiamąjį susirinkimą nurodoma Biuro steigiamojo susirinkimo data, vieta ir darbotvarkės projektas. Atvykę į Biuro steigiamąjį susirinkimą asmenys pasirašytinai registruojami registravimo sąraše, o šį sąrašą pasirašo susirinkimo pirmininkas ir sekretorius.
>>> 2. Biuro steigiamasis susirinkimas gali priimti nutarimus, jeigu jame dalyvauja daugiau kaip pusė draudimo įmonių, gavusių Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdybos leidimus vykdyti transporto priemonių savininkų ir valdytojų civilinės atsakomybės privalomąjį draudimą, atstovų. Jeigu nėra kvorumo, per 15 dienų turi būti sušauktas pakartotinis Biuro steigiamasis susirinkimas. Jis turi teisę priimti nutarimus pagal darbotvarkę, nesvarbu, kiek draudimo įmonių atstovų susirenka. Biuro steigiamojo susirinkimo nutarimai priimami paprasta balsų dauguma. Kiekvienas steigėjas balsuodamas turi po vieną balsą. Biuro steigiamojo susirinkimo nutarimai pateikiami protokole, jį pasirašo Biuro steigiamojo susirinkimo pirmininkas, sekretorius ir susirinkimo įgaliotas pasirašyti steigėjas.
3. Biuro steigimo sutartį pasirašiusios ir Biuro įstatus priėmusios draudimo įmonės sumoka stojamąjį Biuro narės mokestį. Tuo atveju, kai po Biuro steigimo sutarties pasirašymo, iki bus įregistruotas Biuras, pasikeičia Biuro steigėjų sudėtis, turi būti sušauktas pakartotinis Biuro steigiamasis susirinkimas ir atitinkamai pakeista Biuro steigimo sutartis bei Biuro įstatai.
4. Biuro steigiamojo susirinkimo priimtus Biuro įstatus Biuro steigiamojo susirinkimo įgaliotas atstovas (atstovai) iki 2001 m. gruodžio 1 d. teikia tvirtinti Finansų ministerijai.
5. Biuras turi būti įregistruotas įstatymų nustatyta tvarka iki 2002 m. sausio 1 d.

### eec24f01e3d0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdyba“, kuri paskutinį teisės aktą registre priėmė 2003-12-23
Register: „Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdyba“ adopted 216 acts, the first 1996-11-18, the last 2003-12-23.
Adopted / register number of the citing law: Lietuvos Respublikos transporto priemonių savininkų ir valdytojų civilinės atsakomybės privalomojo draudimo įstatymo įgyvendinimo įstatymas

### 762cc5de626c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdyba“, kuri paskutinį teisės aktą registre priėmė 2003-12-23
Register: „Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdyba“ adopted 216 acts, the first 1996-11-18, the last 2003-12-23.
Adopted / register number of the citing law: Lietuvos Respublikos transporto priemonių savininkų ir valdytojų civilinės atsakomybės privalomojo draudimo įstatymo įgyvendinimo įstatymas

---

## Dėl Lietuvos Respublikos prokuratūros įstatymo įgyvendinimo
Citing article, whole:
5 straipsnis. Lietuvos Respublikos generaliniam prokurorui
>>> ¶1 pavedama parengti ir iki 1994 m. rugsėjo 10 d. Lietuvos
¶2 Respublikos Seimo Pirmininkui pateikti Tarnybos Lietuvos
¶3 Respublikos prokuratūroje statuto projektą.
¶4 Lietuvos Respublikos Seimas priima Tarnybos Lietuvos
¶5 Respublikos prokuratūroje statutą iki 1994 m. lapkričio 1 dienos.

### x4321b1654a2
Tool says: a time limit has passed.
Details: terminas 1994-09-10 ankstesnis už priėmimo datą 1994-10-13 | limit: 1994-09-10, adopted: 1994-10-13
Adopted / register number of the citing law: Dėl Lietuvos Respublikos prokuratūros įstatymo įgyvendinimo

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, whole:
21 straipsnis. Bendrasis kario statusas
1. Karys yra Lietuvos valstybės gynėjas.
2. Kario tarnyba reikalauja specialių ištikimybės valstybei santykių, kuriuos reglamentuoja įstatymai ir kiti teisės aktai. Kario statusą nustato šis ir kiti kariuomenės veiklą bei karo tarnybą reglamentuojantys įstatymai, statutai ir kiti teisės aktai. Išskyrus įstatymų ir kitų teisės aktų nustatytus atvejus, darbo ir valstybės tarnybos santykius reglamentuojantys įstatymai ir kiti teisės aktai kariams netaikomi.
3. Kariai naudojasi Lietuvos Respublikos Konstitucijos garantuojamomis žmogaus teisėmis ir laisvėmis. Karių naudojimasis teisėmis į privataus gyvenimo apsaugą, tarnybos vietos garantijas, poilsį ir laisvalaikį, susivienijimų laisves, gyvenamosios vietos pasirinkimą ir laisvą kilnojimąsi, tarnybinio būsto neliečiamybę, susirinkimų, grupinių peticijų, žinių skleidimo ir nuomonės reiškimo būdus įstatymais ir įstatymų patvirtintais statutais gali būti apribojamas tik tiek, kiek yra būtina kario pareigoms atlikti, karinei drausmei ir paklusnumui bei tarnybos tikslams užtikrinti. Minties, tikėjimo ir sąžinės laisvė kariui garantuojama ir nevaržoma.
4. Kario tarnybos dienos ir suminė savaitės tarnybos trukmė nėra apribota ir priklauso nuo tarnybos poreikių. Detalius tarnybos dienos reikalavimus, kariui suteikiamą paros ir savaitės poilsį, užtikrinantį jo sveikatos bei darbingumo atgavimą, nustato statutai ir kiti krašto apsaugos sistemą reglamentuojantys teisės aktai. Kai dėl priežasčių, susijusių su profesinės karo tarnybos užduočių atlikimo specifika, krašto apsaugos ministro nustatytais atvejais nustatytas poilsis negali būti suteiktas, profesinės karo tarnybos kariui, užtikrinant minimalų poilsio laiką, už nesuteiktas poilsio dienas išmokama kompensacija, kuri apskaičiuojama proporcingai kariui nustatyto to mėnesio, kurį priimtas sprendimas mokėti kompensaciją, tarnybinio atlyginimo dydžiui, mėnesio darbo dienų skaičiui ir nesuteiktų poilsio dienų skaičiui.
5. Karys, kurio teisės, garantuotos šio įstatymo ar susijusios su kario tarnyba krašto apsaugos sistemoje, yra pažeistos, gali kreiptis į aukštesnįjį vadą ar krašto apsaugos generalinį inspektorių. Šie privalo ištirti faktus ir imtis priemonių, kad pažeidimai nedelsiant būtų pašalinti.
6. Kiekvieno kario žmogaus orumas turi būti gerbiamas, karys neturi patirti pažeminimo.
7. Lietuvos Respublikos piliečiai kario statusą įgyja:
1) privalomąją pradinę karo tarnybą atlikti paskirti karo prievolininkai – nuo atvykimo į karinį vienetą arba nuo perėjimo į karinio viršininko pavaldumą momento;
2) profesinės karo tarnybos kariai – nuo priėmimo į profesinę karo tarnybą dienos;
3) kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai, taip pat aktyviojo kariuomenės personalo ir rezervo kariai – nuo to momento, kai pagal tarnybos ar karinių mokymų įsakymą atvyksta į paskirtą vietą ir prisistato kariniam viršininkui;
4) kariūnai – nuo priėmimo į karo mokymo įstaigą dienos;
5) karo prievolininkai, pašaukti atlikti karo tarnybą paskelbus mobilizaciją, – nuo atvykimo į karinį vienetą arba nuo perėjimo į karinio viršininko pavaldumą momento.
8. Karys atlieka karo tarnybą krašto apsaugos sistemoje. Įstatymų ir kitų teisės aktų nustatytais atvejais ir tvarka karys gali atlikti tarnybą kitose valstybės, užsienio valstybių ar tarptautinėse institucijose.
9. Karys privalo laikytis karių etikos kodekso reikalavimų. Šį kodeksą tvirtina krašto apsaugos ministras kariuomenės vado teikimu.
>>> 10. Lietuvos Respublikos piliečiui, profesinėje karo tarnyboje ir (ar) savanoriškoje nenuolatinėje karo tarnyboje ištarnavusiam ne mažiau kaip 20 metų arba nepertraukiamai ne mažiau kaip 30 dienų dalyvavusiam tarptautinėse operacijose ar specialiosiose misijose, arba garbingai atliekant tarnybą paleistam iš karo tarnybos dėl sveikatos sutrikimo, kuris atsirado dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar dėl priežasčių, susijusių su kario statusu, arba SSRS karinės agresijos laikotarpiu, 1991 m. sausio 11 d. – rugpjūčio 21 d., tarnaujant krašto apsaugos sistemoje gynusiam Lietuvos laisvę ir nepriklausomybę ir tarnavusiam iki 1993 m. rugpjūčio 31 d., iki Rusijos kariuomenės išvedimo iš Lietuvos Respublikos teritorijos, suteikiamas Lietuvos kariuomenės veterano vardas.

### x0f8571ef777
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 1998-05-05 | limit: 1993-08-31, adopted: 1998-05-05
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos kibernetinio saugumo įstatymas
Citing article, whole:
25 straipsnis. Spragų paieška ir atskleidimas
1. Spragų paieška ir atskleidimas laikomi teisėtais ir tokius veiksmus atlikusiam subjektui neužtraukia teisinės atsakomybės tik tais atvejais, kai spragų paieška atliekama kibernetinio saugumo subjektų valdomose ir tvarkomose tinklų ir informacinėse sistemose, laikantis šio straipsnio 2 dalyje, nacionalinės spragų atskleidimo tvarkos apraše, tvirtinamame krašto apsaugos ministro, ir (ar) kibernetinio saugumo subjekto nustatytos spragų atskleidimo tvarkos apraše, taip pat šio straipsnio 6 dalyje nustatytų apribojimų.
2. Atliekant spragų paiešką laikomasi šių apribojimų:
1) negali būti trikdomas ar keičiamas tinklų ir informacinės sistemos darbas, funkcionalumas, teikiamos paslaugos ir duomenų prieinamumas ar vientisumas;
2) įsitikinus, kad spraga yra, nutraukiama spragos paieškos veikla, susijusi su aptikta spraga;
3) subjektas, atlikęs spragų paiešką, ne vėliau kaip per 24 valandas nuo spragų paieškos pradžios (paiešką tęsiant ilgiau kaip 24 valandas – kas 24 valandas) turi parengti nacionalinės spragų atskleidimo tvarkos apraše ar kibernetinio saugumo subjekto nustatytos spragų atskleidimo tvarkos apraše nustatyto turinio informaciją apie spragų paieškos rezultatus ir ją pateikti Nacionaliniam kibernetinio saugumo centrui nacionalinės spragų atskleidimo tvarkos apraše nustatyta tvarka ir (ar) kibernetinio saugumo subjektui, kurio tinklų ir informacinėje sistemoje atlikta spragų paieška, šio kibernetinio saugumo subjekto nustatytos spragų atskleidimo tvarkos apraše nustatyta tvarka;
4) nesiekiama be reikalo, daugiau, negu reikia spragai patvirtinti, stebėti, fiksuoti, perimti, įgyti, laikyti, atskleisti, kopijuoti, keisti, naikinti, gadinti, šalinti, naikinti kibernetinio saugumo subjekto valdomų ir (ar) tvarkomų duomenų;
5) atskleidžiant spragą nenaudojami pastebėti, užfiksuoti, perimti, atskleisti asmens duomenys;
6) nebandoma atspėti slaptažodžių, nenaudojami neteisėtai gauti slaptažodžiai ir nėra manipuliuojama kibernetinio saugumo subjekto darbuotojais ar kitais subjektais, turinčiais teisę naudotis viešai neskelbtina informacija, reikšminga spragų paieškai;
>>> 7) nesidalijama informacija apie aptiktą spragą, išskyrus šios dalies 3 punkte ir šio straipsnio [[6 dalyje]] nustatytus atvejus, taip pat kai informacija apie aptiktą spragą yra registruojama Europos pažeidžiamumų duomenų bazėje.
3. Subjektas, surinkęs informaciją apie spragą, turi teisę šią informaciją anonimiškai pateikti Nacionaliniam kibernetinio saugumo centrui, išsaugodamas nacionalinės spragų atskleidimo tvarkos apraše nurodytą informaciją apie spragų paieškos rezultatų pateikimą. Nacionalinis kibernetinio saugumo centras užtikrina apie spragą pranešusio subjekto anonimiškumą. Šioje dalyje nurodytą informaciją apie spragų paieškos rezultatų pateikimą subjektas, surinkęs informaciją apie spragą ir ją pateikęs anonimiškai, privalo saugoti 12 metų nuo pranešimo Nacionaliniam kibernetinio saugumo centrui pateikimo dienos.
4. Spragų atskleidimo Nacionaliniam kibernetinio saugumo centrui tvarka, Nacionaliniam kibernetinio saugumo centrui teikiamos informacijos apie spragas turinys, trumpesnio kaip 90 kalendorinių dienų informacijos apie aptiktą spragą atskleidimo kitiems, negu nurodyti šio straipsnio 2 dalies 3 punkte, subjektams termino nustatymo tvarka nustatomi nacionalinės spragų atkleidimo tvarkos apraše.
5. Kibernetinio saugumo subjektas turi teisę nustatyti spragų savo valdomose ir (ar) tvarkomose tinklų ir informacinėse sistemose atskleidimo tvarką ir nustatyti kitus spragų paieškos apribojimus, negu numatyta šio straipsnio 2 dalyje, arba jų atsisakyti. Kibernetinio saugumo subjekto nustatytame spragų atskleidimo tvarkos apraše nustatyti spragų paieškos apribojimai negali būti griežtesni, negu nurodyti šio straipsnio 2 dalyje. Kibernetinio saugumo subjekto nustatytame spragų atskleidimo tvarkos apraše negali būti nustatoma informacijos apie spragas pateikimo Nacionalinio kibernetinio saugumo centrui tvarka ir numatomos šio straipsnio 6 dalyje nustatyto reguliavimo išimtys.
6. Subjektas, nustatęs spragą, laikydamasis šio straipsnio 1 dalyje nurodytų apribojimų, turi teisę informaciją apie aptiktą spragą, tačiau ne daugiau, negu buvo pateikta Nacionaliniam kibernetinio saugumo centrui ir (ar) kibernetinio saugumo subjektui, atskleisti kitiems, negu nurodyti šio straipsnio 2 dalies 3 punkte, subjektams ne anksčiau kaip po 90 kalendorinių dienų nuo informacijos apie spragą pateikimo Nacionaliniam kibernetinio saugumo centrui ir (ar) kibernetinio saugumo subjektui dienos. Nacionalinis kibernetinio saugumo centras, įvertinęs spragos sudėtingumą ir jos ištaisymo galimybes, nacionalinės spragų atskleidimo tvarkos apraše nustatyta tvarka turi teisę nustatyti trumpesnį informacijos apie aptiktą spragą atskleidimo kitiems, negu nurodyti šio straipsnio 2 dalies 3 punkte, subjektams terminą, tačiau ne trumpesnį kaip 3 kalendorinės dienos.
V SKYRIUS
PATIKRINIMAI IR VYKDYMO UŽTIKRINIMO PRIEMONĖS

### 890125b9203c
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 25 str. 2 d. 7 p. siunčia į 25 str. 6 d., o 25 str. 6 d. ( kibernetinio saugumo įstatymas) siunčia atgal į 25 str. 2 d. 3 p.
Reference: „6 dalyje“ at 25 str. 2 d. 7 p.
The other provision (25 str. 6 d.): Nacionalinis kibernetinio saugumo centras, įvertinęs spragos sudėtingumą ir jos ištaisymo galimybes, nacionalinės spragų atskleidimo tvarkos apraše nustatyta tvarka turi teisę nustatyti trumpesnį informacijos apie aptiktą spragą atskleidimo kitiems, negu nurodyti šio straipsnio 2 dalies 3 punkte, subjektams terminą, tačiau ne trumpesnį kaip 3 kalendorinės dienos.
Adopted / register number of the citing law: Lietuvos Respublikos kibernetinio saugumo įstatymas

---

## Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas
Citing article, whole:
17 straipsnis. Kitos tarnybos rezerve atlikimo sąlygos ir šaukimo į šią tarnybą tvarka
>>> 1. Į kitą tarnybą rezerve gali būti šaukiami karo prievolininkai dalyvauti mokymuose ar pratybose iki 14 dienų per metus, vykdyti Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 18 straipsnio 1 dalies 1 ir 2 punktuose nustatytų ir Karinės jėgos naudojimo statuto 9 straipsnio 1 dalyje nustatytų užduočių bei atlikti karo tarnybos mobilizacijos ir karo padėties metu. Karo prievolininkai pagrindiniam kariniam parengtumui įgyti su jų sutikimu gali būti siunčiami į kitos, negu numatyta šioje dalyje, trukmės mokymus ar pratybas. Mokymų ir pratybų programas, trukmę ir periodiškumą nustato Lietuvos kariuomenės vadas.
2. Šaukimo į mokymus ir pratybas pradžią ir pabaigą nustato krašto apsaugos ministras. Apie šaukimo pradžią ir pabaigą prieš vieną mėnesį ar iki šaukimo į mokymus ir pratybas pradžios paskelbiama per krašto apsaugos sistemos institucijų informacinės visuomenės informavimo priemones ir (ar) visuomenės informavimo priemones. Kai priimamas sprendimas šaukti karo prievolininkus į kitą tarnybą rezerve vykdyti tarnybos užduočių, apie šaukimo pradžią paskelbiama nedelsiant, bet ne vėliau kaip per 2 darbo dienas nuo sprendimo priėmimo dienos per krašto apsaugos sistemos institucijų informacinės visuomenės informavimo ir (ar) visuomenės informavimo priemones.
>>> 3. Lietuvos kariuomenės vadas, atsižvelgdamas į krašto apsaugos ministro nustatytą į mokymus ir pratybas šaukiamų karo prievolininkų skaičių, tvirtina atitinkamų kalendorinių metų mokymų ir pratybų planą, kuriame nustatomi kariniai vienetai, kuriuose bus vykdomi mokymai ir pratybos, ir mokymuose ir pratybose dalyvaujančių karo prievolininkų skaičių.
4. Šaukimas vykdomas, iki pašaukiamas krašto apsaugos ministro nustatytas kitą tarnybą rezerve atliksiančių karių skaičius. Į kitą tarnybą rezerve šaukiami pagal individualias savybes, patirtį, parengimą ir turimą kvalifikaciją pareigoms, į kurias planuojama skirti, tinkami karo prievolininkai.
5. Karo prievolininkai, pašaukti į mokymus ir pratybas ar vykdyti tarnybos užduočių, tarnybos laikotarpiu karinio vieneto vado (viršininko) skiriami į pareigas kariniame vienete ir pasibaigus tarnybos laikotarpiui atleidžiami iš jų.
6. Karo prievolininkai skiriami atlikti kitą tarnybą rezerve tik teisės aktų nustatyta tvarka patikrinus jų sveikatą ir nustačius, kad jie tinkami atlikti šią tarnybą.
7. Rezervo kariai atleidžiami iš pareigų nepasibaigus tarnybos laikotarpiui, kai:
1) jie priimami į profesinę karo tarnybą;
2) jie paskiriami į savanorišką nenuolatinę karo tarnybą;
3) jie pašaukiami į privalomąją pradinę karo tarnybą;
4) jis netenka Lietuvos Respublikos pilietybės arba kai jis, be Lietuvos Respublikos pilietybės, įgyja į Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 36 straipsnio 12^1 dalyje nurodytą sąrašą įtrauktų valstybių pilietybę ar paaiškėja, kad turi tokios valstybės pilietybę;
5) jie atleidžiami nuo karo prievolės;
6) patikrinus sveikatos būklę paaiškėja, kad jie netinkami kitai tarnybai rezerve;
7) atsiranda šio įstatymo 10 straipsnio 1 dalies 4–15 punktuose nustatytos aplinkybės;
8) sutrinka jų sveikata ir sveikatos sutrikimas gali nesibaigti iki mokymų, pratybų ar tarnybos užduočių vykdymo laikotarpio pabaigos.
8. Šaukimo į kitą rezervo tarnybą tvarką, taip pat pašauktų karo prievolininkų skyrimo į pareigas kariniame vienete ir atleidimo iš jų tvarką nustato krašto apsaugos ministras. Kita tarnyba rezerve atliekama Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo nustatytomis sąlygomis ir tvarka.

### efefd09d5516
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas

### 600725aac389
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas

---

## LIETUVOS RESPUBLIKOS GYVENTOJŲ PAJAMŲ MOKESČIO ĮSTATYMO NR. IX-1007 6, 13^1, 16, 17, 18, 18^2, 19, 20, 21, 23, 27, 29, 34 IR 35 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
4 straipsnis. 17 straipsnio pakeitimas
1. Pakeisti 17 straipsnio 1 dalies 14 punktą ir jį išdėstyti taip:
>>> „14) darbuotojo naudai darbdavio mokamų gyvybės draudimo įmokų pagal gyvybės draudimo sutartį, sudarytą iki 2012 m. gruodžio 31 d., kai draudimo sutarties terminas ne trumpesnis kaip 10 metų arba kai draudimo išmoka išmokama apdraustajam sulaukus 55 metų, ir 350 eurų per mokestinį laikotarpį sumos neviršijančių draudimo įmokų už papildomą (savanorišką) sveikatos draudimą, kai draudimo objektas yra apdraustojo sveikatos priežiūros paslaugų apmokėjimas, ir pensijų įmokų į pensijų sąskaitą pensijų fonde suma, per mokestinį laikotarpį neviršijanti 25 procentų per mokestinį laikotarpį darbuotojui apskaičiuotų su darbo santykiais susijusių pajamų;“.
2. Pakeisti 17 straipsnio 1 dalies 14^1 punktą ir jį išdėstyti taip:
„14^1) darbuotojo naudai darbdavio mokamų gyvybės draudimo įmokų pagal gyvybės draudimo sutartį, sudarytą nuo 2013 m. sausio 1 d., kai draudimo sutarties terminas ne trumpesnis kaip 10 metų arba kai draudimo išmoka išmokama apdraustajam, kuriam iki senatvės pensijos amžiaus, nustatyto gyvybės draudimo sutarties sudarymo metu galiojusiame Valstybinių socialinio draudimo pensijų įstatyme, yra likę ne daugiau kaip 5 metai, ir 350 eurų per mokestinį laikotarpį sumos neviršijančių draudimo įmokų už papildomą (savanorišką) sveikatos draudimą, kai draudimo objektas yra apdraustojo sveikatos priežiūros paslaugų apmokėjimas, ir pensijų įmokų į pensijų sąskaitą pensijų fonde suma, per mokestinį laikotarpį neviršijanti 25 procentų per mokestinį laikotarpį darbuotojui apskaičiuotų su darbo santykiais susijusių pajamų;“.
3. Pakeisti 17 straipsnio 1 dalies 28 punktą ir jį išdėstyti taip:
„28) ne individualios veiklos turto pardavimo ar kitokio perleidimo nuosavybėn pajamos, gautos pardavus ar kitaip perleidus nuosavybėn kilnojamąjį daiktą (įskaitant kilnojamąjį pagal prigimtį daiktą, kuris nekilnojamuoju pripažįstamas pagal įstatymus), jeigu šios rūšies daiktui pagal Lietuvos Respublikos teisės aktus privaloma teisinė registracija ir šis daiktas yra nustatyta tvarka įregistruotas Europos ekonominės erdvės valstybėje, jeigu toks daiktas įsigytas anksčiau negu prieš 3 metus iki jo pardavimo ar kitokio perleidimo nuosavybėn; turto pardavimo ar kitokio perleidimo nuosavybėn pajamos, gautos per mokestinį laikotarpį pardavus ar kitaip perleidus nuosavybėn šios dalies 53 ir 54 punktuose nenurodytą nekilnojamąjį pagal prigimtį daiktą, esantį Europos ekonominės erdvės valstybėje, jeigu toks daiktas įsigytas anksčiau negu prieš 5 metus iki jo pardavimo ar kitokio perleidimo nuosavybėn;“.
4. Pakeisti 17 straipsnio 1 dalies 33 punktą ir jį išdėstyti taip:
„33) mokyklų studentų ir mokinių stipendijos ir pašalpos, kurioms mokėti naudojamos Lietuvos Respublikos valstybės biudžeto ir savivaldybių biudžetų lėšos; vienetų (išskyrus pelno nesiekiančius vienetus) mokyklų studentams ir mokiniams pagal vieneto, mokyklos ir studento ar mokinio pasirašytas trišales sutartis mokamos stipendijos, skirtos studento ar mokinio mokymosi ir pragyvenimo reikmėms apmokėti, jeigu stipendijos mokėjimo laikotarpiu stipendijos gavėjas nėra stipendiją mokančio vieneto daugiau kaip 10 procentų akcijų (dalių, pajų) savininkas, darbuotojas arba stipendiją mokančio vieneto daugiau kaip 10 procentų akcijų (dalių, pajų) savininko arba darbuotojo šeimos narys ir tokia stipendija nėra susijusi su stipendijos gavėjo šiems vienetams atliktais arba atliekamais darbais, suteiktomis arba teikiamomis paslaugomis, o metinė stipendijos suma neviršija 2 500 eurų per mokestinį laikotarpį; taip pat vienetų mokamos stipendijos tyrėjams, kaip jie apibrėžiami Lietuvos Respublikos mokslo ir studijų įstatyme, vykdantiems mokslinių tyrimų ir eksperimentinės plėtros projektą, kai yra pasirašyta trišalė sutartis tarp vieneto, Europos ekonominės erdvės valstybių ar užsienio valstybių, su kuriomis Lietuvos Respublika yra sudariusi ir taiko dvigubo apmokestinimo išvengimo sutartis, aukštosios mokyklos ar mokslinių tyrimų instituto ir tyrėjo;“.
5. Pakeisti 17 straipsnio 1 dalies 55 punktą ir jį išdėstyti taip:
„55) 1/4 metinio neapmokestinamojo pajamų dydžio, nurodyto šio įstatymo 20 straipsnio 1 dalies 1 punkte, per mokestinį laikotarpį neviršijančios pajamos, gautos kaip atlygis teikiant paslaugas pagal paslaugų kvitą, kai šių paslaugų teikimą nustato Lietuvos Respublikos žemės ūkio ir miškininkystės paslaugų teikimo pagal paslaugų kvitą įstatymas;“.

### xccb886ae143
Tool says: a time limit has passed.
Details: terminas 2012-12-31 ankstesnis už priėmimo datą 2025-06-26 | limit: 2012-12-31, adopted: 2025-06-26
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS GYVENTOJŲ PAJAMŲ MOKESČIO ĮSTATYMO NR. IX-1007 6, 13^1, 16, 17, 18, 18^2, 19, 20, 21, 23, 27, 29, 34 IR 35 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos teisėjų atlyginimų įstatymas
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. Mokėjimas už Konstitucinio Teismo, bendrosios kompetencijos ir specializuotų teismų teisėjų darbą poilsio ir švenčių dienomis ir pavadavimą bei bendrosios kompetencijos ir specializuotų teismų teisėjų budėjimą
1. Konstitucinio Teismo teisėjams už darbą poilsio ir švenčių dienomis mokama, kai jie atlieka Lietuvos Respublikos Konstitucinio Teismo įstatyme nustatytas funkcijas, ku […]
2. Bendrosios kompetencijos ir specializuotų teismų teisėjams už darbą poilsio ir švenčių dienomis mokama, kai jie atlieka Lietuvos Respublikos baudžiamojo proceso kodeks […]
3. Bendrosios kompetencijos ir specializuotų teismų teisėjams už budėjimą poilsio ir švenčių dienomis mokama, kai pagal bendrosios kompetencijos ar specializuoto teismo p […]
4. Bendrosios kompetencijos ar specializuoto teismo teisėjui jo pasirinkimu už darbą ir budėjimą bendrosios kompetencijos ar specializuotame teisme poilsio ir švenčių die […]
5. Bendrosios kompetencijos ar specializuoto teismo teisėjui už budėjimą poilsio ir švenčių dienomis namuose mokamas 50 procentų jo pareiginės algos dydžio atlygis propor […]
6. Konstitucinio Teismo teisėjui už darbą poilsio ir švenčių dienomis, bendrosios kompetencijos ir specializuotų teismų teisėjams už darbą ir budėjimą poilsio ir švenčių  […]
>>> 7. Kai Konstitucinio Teismo įstatymo nustatyta tvarka Konstitucinio Teismo pirmininko pareigas laikinai eina Konstitucinio Teismo pirmininko paskirtas šio teismo teisėjas, o kai Konstitucinio Teismo pirmininko ar jo paskirto eiti šias pareigas teisėjo nėra, – vyriausias pagal amžių Konstitucinio Teismo teisėjas arba Aukščiausiojo Teismo, Apeliacinio teismo ar apygardos teismo pirmininką Lietuvos Respublikos teismų įstatymo nustatyta tvarka pavaduoja didesnį šiame teisme teisėjo darbo stažą turintis skyriaus pirmininkas, jiems mokama atitinkamai Konstitucinio Teismo, Aukščiausiojo Teismo, Apeliacinio teismo ar apygardos teismo pirmininko pareiginė alga. Kai bendrosios kompetencijos ar specializuoto teismo pirmininką, pirmininko pavaduotoją ar skyriaus pirmininką Teismų įstatymo nustatyta tvarka pavaduoja didžiausią darbo stažą šiame teisme turintis bendrosios kompetencijos ar specializuoto teismo teisėjas, jam mokama atitinkamai bendrosios kompetencijos ar specializuoto teismo pirmininko, pirmininko pavaduotojo ar skyriaus pirmininko pareiginė alga.
8. Mokėjimo už bendrosios kompetencijos ir specializuotų teismų teisėjų darbą ir budėjimą poilsio ir švenčių dienomis ir pavadavimą tvarką nustato Teisėjų taryba.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
teisėjų atlyginimų įstatymo
priedas
LIETUVOS RESPUBLIKOS KONSTITUCINIO TEISMO IR BENDROSIOS KOMPETENCIJOS IR SPECIALIZUOTŲ TEISMŲ TEISĖJŲ PAREIGINĖS ALGOS KOEFICIENTAI
I SKYRIUS
LIETUVOS RESPUBLIKOS KONSTITUCINIO TEISMO TEISĖJŲ PAREIGINĖS ALGOS KOEFICIENTAI
Eil. Nr.
Pareigybė
Pareiginės algos koeficientas (baziniais dydžiais)
1.
Konstitucinio Teismo pirmininkas
(ar pirmininką pavaduojantis Konstitucinio Teismo teisėjas)
4,9
2.
Konstitucinio Teismo teisėjas
4,4
II SKYRIUS
BENDROSIOS KOMPETENCIJOS IR SPECIALIZUOTŲ TEISMŲ TEISĖJŲ PAREIGINĖS ALGOS KOEFICIENTAI
Eil.
Nr.
Teismo pavadinimas
Pareiginės algos koeficientas (baziniais dydžiais)
pirmininko ar pirmininką pavaduojančio teisėjo
(kai nėra pirmininko pavaduotojo pareigybės)
pirmininko pavaduotojo ar jį pavaduojančio teisėjo
skyriaus pirmininko
ar jį pavaduojančio teisėjo
teisėjo
1.
Lietuvos Aukščiausiasis Teismas
4,9
–
4,4
4,1
2.
Lietuvos vyriausiasis administracinis teismas
4,7
4,2
–
4,0
3.
Lietuvos apeliacinis teismas
4,5
–
4,1
3,8
4.
Apygardos teismas
4,2
–
3,8
3,6
5.
Apygardos administracinis teismas
4,2
3,8
–
3,6
6.
Apylinkės teismas
4,1
3,6
–
3,5
_____________________“.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo 3 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 3 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 2 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2011-02-14, Žin., 2011, Nr. 20-967 (2011-02-17), i. k. 1111000NUTARG111145
Dėl Lietuvos Respublikos teisėjų atlyginimų įstatymo (2008 m. lapkričio 6 d. redakcija) 4 straipsnio 2 dalies 2 punkto, 5 straipsnio 1 dalies, 6 straipsnio 1 dalies atiti […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 2 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 3 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 2 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 3 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 3 straipsnio pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo priedėlio pakeitimo įstatymo 2 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo Nr. X-1771 priedėlio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo Nr. X-1771 4 straipsnio pakeitimo ir Įstatymo papildymo 5-1 straipsniu įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų atlyginimų įstatymo Nr. X-1771 pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėjų darbo apmokėjimo įstatymo Nr. X-1771 pakeitimo įstatymas

### a660d7a82f1f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos teisėjų atlyginimų įstatymas

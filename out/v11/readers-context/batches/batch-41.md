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

## Lietuvos Respublikos mokėjimų įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Atvirojo ryšio sąsaja – viešai prieinama techninė sąsaja ryšiams tarp sąskaitas tvarkančių mokėjimo paslaugų teikėjų, mokėjimo inicijavimo paslaugos teikėjų, sąskaitos […]
2. Autentiškumo patvirtinimas – procedūra, kuria mokėjimo paslaugų teikėjas tikrina mokėjimo paslaugų vartotojo tapatybę arba mokėjimo priemonės, įskaitant jos personaliz […]
3. Bendroji mokėjimo paslaugų sutartis (toliau – bendroji sutartis) – sutartis, kuria reglamentuojamas atskirų ir paskesnių mokėjimo operacijų vykdymas ir kurioje gali bū […]
4. Darbo diena – mokėjimo paslaugų teikėjo nustatyta diena, kurią mokėtojo mokėjimo paslaugų teikėjas arba gavėjo mokėjimo paslaugų teikėjas, dalyvaujantis vykdant mokėji […]
5. Neteko galios nuo 2025-07-01
6. Elektroninių pinigų įstaiga – Elektroninių pinigų ir elektroninių pinigų įstaigų įstatyme apibrėžta elektroninių pinigų įstaiga, kitos valstybės narės elektroninių pin […]
7. Neteko galios nuo 2025-07-01
8. Neteko galios nuo 2025-07-01
9. Fizinis mokėjimo paslaugų vartotojas (toliau – vartotojas) – siekiantis sudaryti arba sudaręs mokėjimo paslaugų sutartį fizinis asmuo, kuris veikia siekdamas tikslų, n […]
10. Gaunamų mokėjimų apdorojimas ‒ mokėjimo paslauga, kai mokėjimo paslaugų teikėjas pagal susitarimą su gavėju sudaro sąlygas šiam gavėjui priimti mokėjimo operacijas, j […]
11. Gavėjas – fizinis arba juridinis asmuo, kita organizacija arba jos padalinys, kurie mokėjimo nurodyme yra numatyti kaip mokėjimo operacijos lėšų gavėjai.
12. Įmonių grupė – Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatyme apibrėžta grupė, taip pat 2014 m. sausio 7 d. Komisijos deleguotojo reglamento (ES) […]
13. Informaciją gaunantis mokėjimo paslaugų teikėjas (toliau – gaunantysis mokėjimo paslaugų teikėjas) – mokėjimo paslaugų teikėjas, kuris iš informaciją perduodančio mok […]
14. Informaciją perduodantis mokėjimo paslaugų teikėjas (toliau – perduodantysis mokėjimo paslaugų teikėjas) – mokėjimo paslaugų teikėjas, kuris gaunančiajam mokėjimo pas […]
15. Komisinis atlyginimas – atlyginimas, kurį mokėjimo paslaugų vartotojas turi mokėti mokėjimo paslaugų teikėjui už mokėjimo operaciją ir (arba) su ja susijusias paslaug […]
16. Kredito įstaiga – Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 1 punkte apibrėžta kredito įstaiga, jos filialas arba užsienio valstybės kredito įstaigos filiala […]
17. Kredito pervedimas – mokėjimo paslauga, kai vadovaudamasis mokėtojo pateiktu mokėjimo nurodymu mokėjimo paslaugų teikėjas, kuriame mokėtojas turi mokėjimo sąskaitą, p […]
18. Lėšos – grynieji pinigai (banknotai ir monetos), pinigai sąskaitoje ir elektroniniai pinigai.
19. Lėšų įskaitymo data – data, kurią naudoja mokėjimo paslaugų teikėjas apskaičiuodamas palūkanas už lėšas, įskaitomas į mokėjimo sąskaitą.
20. Lėšų likučio viršijimas – sąskaitos lėšų pereikvojimas, dėl kurio numanomai sutikta bendrojoje sutartyje, kai mokėjimo paslaugų teikėjas leidžia mokėjimo paslaugų var […]
21. Lėšų nurašymo data – data, kurią naudoja mokėjimo paslaugų teikėjas apskaičiuodamas palūkanas už lėšas, nurašomas iš mokėjimo sąskaitos.
22. Mokėjimo inicijavimo paslauga – mokėjimo paslauga, kai mokėjimo paslaugų vartotojo prašymu mokėjimo nurodymas inicijuojamas iš mokėjimo sąskaitos, atidarytos kito mok […]
23. Mokėjimo inicijavimo paslaugos teikėjas – mokėjimo paslaugų teikėjas, kuris teikia mokėjimo inicijavimo paslaugą.
24. Mokėjimo įstaiga – Lietuvos Respublikos mokėjimo įstaigų įstatyme apibrėžta mokėjimo įstaiga, kitos valstybės narės mokėjimo įstaiga arba jų filialai.
25. Mokėjimo nurodymas – mokėtojo arba gavėjo nurodymas savo mokėjimo paslaugų teikėjui įvykdyti mokėjimo operaciją.
26. Mokėjimo operacija – mokėtojo, mokėtojo vardu arba gavėjo inicijuotas lėšų įmokėjimas, pervedimas arba išėmimas neatsižvelgiant į mokėtojo ir gavėjo pareigas, kuriomi […]
27. Mokėjimo paslauga – bet kuri šio įstatymo 5 straipsnyje nurodyta paslauga.
28. Mokėjimo paslaugų teikėjas – bet kuris šio įstatymo 6 straipsnyje nurodytas subjektas, kuris teikia šio įstatymo 5 straipsnyje nustatytas mokėjimo paslaugas.
29. Mokėjimo paslaugų teikėjo buveinės valstybė narė (toliau – buveinės valstybė narė) – valstybė narė, kurioje registruota mokėjimo paslaugų teikėjo buveinė. Jeigu kitoj […]
30. Mokėjimo paslaugų teikėjo ir mokėjimo paslaugų vartotojo susitarimas (toliau – susitarimas) – rašytinis ar kitokios formos šalių susitarimas, nustatytas bendrojoje mo […]
31. Mokėjimo paslaugų vartotojas – fizinis arba juridinis asmuo, kita organizacija arba jos padalinys, kurie naudojasi mokėjimo paslaugomis kaip mokėtojai ir (arba) gavėj […]
32. Mokėjimo priemonė – personalizuota priemonė ir (arba) tam tikros procedūros, dėl kurių susitaria mokėjimo paslaugų vartotojas ir mokėjimo paslaugų teikėjas ir kurias  […]
33. Mokėjimo priemonių išleidimas – mokėjimo paslauga, kai mokėjimo paslaugų teikėjas pagal susitarimą su mokėtoju suteikia jam mokėjimo priemonę mokėjimo operacijoms ini […]
34. Mokėjimo sąskaita – vieno ar kelių mokėjimo paslaugų vartotojų vardu atidaryta sąskaita, naudojama mokėjimo operacijoms vykdyti.
35. Mokėjimo sąskaitos ir kito su mokėjimo sąskaita nesusijusio produkto arba paslaugos grupavimas – mokėjimo sąskaitos ir kito su mokėjimo sąskaita nesusijusio produkto  […]
36. Mokėjimo sąskaitos ir kito su mokėjimo sąskaita nesusijusio produkto arba paslaugos siejimas – mokėjimo sąskaitos ir kito su mokėjimo sąskaita nesusijusio produkto ar […]
37. Mokėjimo sąskaitos perkėlimas – vartotojo prašymu atliekamas informacijos apie visus arba kai kuriuos periodinio kredito pervedimo nurodymus, periodines tiesioginio d […]
38. Neteko galios nuo 2025-07-01
39. Mokėjimo sistema – lėšų pervedimo sistema, kuri tvarkoma pagal bendras tos sistemos taisykles ir kuriai nustatyta standartizuota mokėjimo operacijų apdorojimo, tarpus […]
40. Mokėtojas – fizinis arba juridinis asmuo, kita organizacija arba jos padalinys, kurie turi mokėjimo sąskaitas ir leidžia vykdyti mokėjimo nurodymus iš tų mokėjimo sąs […]
40^1. Momentinis kredito pervedimas – kredito pervedimas, kuris bet kurią dieną ir bet kuriuo paros metu įvykdomas nedelsiant.
41. Neskelbtini mokėjimo duomenys – duomenys, įskaitant personalizuotus saugumo duomenis, kurie, jeigu būtų atskleisti, gali būti panaudoti vykdant sukčiavimą ar kitu net […]
42. Nuotolinė mokėjimo operacija – mokėjimo operacija, inicijuojama internetu arba kitokiu nuotoliniu ryšiu.
43. Nuotolinio ryšio priemonė – priemonė, kurią galima naudoti mokėjimo paslaugų sutarčiai per atstumą sudaryti, kai mokėjimo paslaugų teikėjas ir mokėjimo paslaugų varto […]
44. Pagrindinė mokėjimo sąskaita – kredito įstaigoje vieno arba kelių vartotojų vardu atidaryta mokėjimo sąskaita, kurią atidarius vykdomos mokėjimo operacijos ir teikiam […]
45. Pagrindinė palūkanų norma – palūkanų norma, kurią nurodo abiem mokėjimo paslaugų sutarties šalims viešai prieinamas šaltinis ir pagal kurią apskaičiuojama palūkanų su […]
46. Pagrindinis valiutos keitimo kursas – valiutos keitimo kursas, kurį nurodo mokėjimo paslaugų teikėjas arba skelbia viešai prieinamas šaltinis ir pagal kurį keičiama v […]
47. Patvarioji laikmena – laikmena, kurioje asmeniškai mokėjimo paslaugų vartotojui skirta informacija saugoma taip, kad su ta informacija būtų galima susipažinti informa […]
48. Periodinio kredito pervedimo nurodymas (toliau – periodinio pervedimo nurodymas) – mokėjimo nurodymas mokėjimo paslaugų teikėjui, kuriame yra mokėtojo mokėjimo sąskai […]
49. Periodinis kredito pervedimas (toliau – periodinis pervedimas) – reguliariai arba iš anksto nustatytomis dienomis atliekamas kredito pervedimas.
50. Personalizuoti saugumo duomenys – autentiškumo patvirtinimo tikslais naudojami duomenys, dėl kurių naudojimo susitarė mokėjimo paslaugų teikėjas ir mokėjimo paslaugų  […]
51. Pinigų perlaida – mokėjimo paslauga, kai lėšos gaunamos iš mokėtojo, neatidarant mokėjimo sąskaitos mokėtojo arba gavėjo vardu, tam, kad tam tikra suma būtų pervesta  […]
52. Sąskaitą tvarkantis mokėjimo paslaugų teikėjas – mokėjimo paslaugų teikėjas, kuris atidarė ir tvarko mokėtojo mokėjimo sąskaitą.
53. Sąskaitos informacijos paslauga – mokėjimo paslauga, kai internetu pateikiama konsoliduota informacija apie vieną ar kelias mokėjimo paslaugų vartotojo turimas mokėji […]
54. Sąskaitos informacijos paslaugos teikėjas – mokėjimo paslaugų teikėjas, kuris teikia sąskaitos informacijos paslaugą.
55. Neteko galios nuo 2025-07-01
56. Saugesnis autentiškumo patvirtinimas – autentiškumo patvirtinimas, kai saugiai naudojami bent du į žinojimo (tai, ką žino tik mokėjimo paslaugų vartotojas), turėjimo  […]
57. Skaitmeninis turinys – skaitmenine forma kuriamos ir pateikiamos prekės ar paslaugos, kurių negalima naudoti fiziškai, o tik naudojant techninį prietaisą.
58. Su mokėjimo sąskaita susijusios paslaugos – visos mokėjimo paslaugų teikėjo vartotojui teikiamos paslaugos, apimančios mokėjimo sąskaitos atidarymą, tvarkymą ir uždar […]
59. Teisėtai valstybėje narėje gyvenantis vartotojas (toliau – teisėtai gyvenantis vartotojas) – fizinis asmuo, kuris pagal Lietuvos Respublikos teisės aktus turi teisę g […]
60. Tiesioginis debetas – mokėjimo paslauga, kurią teikiant lėšos nurašomos iš mokėtojo mokėjimo sąskaitos, kai mokėjimo operaciją inicijuoja gavėjas, remdamasis gavėjui, […]
61. Unikalus identifikatorius – raidžių, skaičių ar simbolių derinys, kurį mokėjimo paslaugų teikėjas suteikia mokėjimo paslaugų vartotojui ir pagal kurį vienareikšmiškai […]
62. Užsienio valstybė – valstybė ne Europos Sąjungos valstybė narė ir ne Europos ekonominės erdvės valstybė.
63. Valstybė narė – Europos Sąjungos valstybė narė, taip pat Europos ekonominės erdvės valstybė.
64. Vienkartinio mokėjimo sutartis – sutartis, kuria reglamentuojamas vienkartinių mokėjimo operacijų vykdymas. Vienkartinėms mokėjimo operacijoms vykdyti nesudaroma bend […]
65. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos elektroninių pinigų ir elektroninių pinigų įstaigų įstatyme, Lietuvos […]
65. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos mobilizacijos ir priimančiosios šalies paramos įstatyme.

### 6e5b4a5b8a8b
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['65']

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Laikinasis administratorius
1. Priežiūros institucija turi teisę su turtu susietų žetonų emitentui ar kriptoturto paslaugų teikėjui paskirti vieną ar daugiau laikinųjų administratorių. Laikinuoju ad […]
2. Laikinuoju administratoriumi skiriamam fiziniam asmeniui ar juridinio asmens vadovui mutatis mutandis taikomi šio įstatymo 4 straipsnio 3 dalyje nustatyti nepriekaišti […]
3. Laikinojo administratoriaus veiklos sąlygos, funkcijos ir jų apribojimai nustatomi laikinojo administravimo paslaugų sutartyje, sudarytoje tarp priežiūros institucijos […]
4. Laikinasis administratorius neatsako už žalą, atsiradusią dėl veiksmų, atliktų vadovaujantis priežiūros institucijos duotais nurodymais. Tokiu atveju už padarytą žalą, […]
5. Laikinasis administratorius savo nuožiūra turi teisę pasitelkti paslaugų teikėjų (įskaitant teisės, apskaitos, audito, valdymo, informacinių technologijų konsultantus) […]
6. Priežiūros institucija, priimdama sprendimą skirti laikinąjį administratorių, gali nustatyti, kad:
1) laikinai sustabdomi su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovų įgaliojimai ir juos laikinai perima paskirtas laikinasis administratorius.  […]
2) su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovų įgaliojimai nėra sustabdomi, o paskirtas laikinasis administratorius laikinai veikia kartu su š […]
7. Priežiūros institucija sprendime dėl laikinojo administratoriaus paskyrimo turi nustatyti laikinojo administratoriaus paskyrimo terminą, įgaliojimus, funkcijas ir veik […]
8. Jeigu laikinasis administratorius skiriamas pagal šio straipsnio 6 dalies 1 punktą, jam gali būti suteikiami kai kurie arba visi Lietuvos Respublikos akcinių bendrovių […]
>>> 9. Jeigu laikinasis administratorius skiriamas pagal šio straipsnio 6 dalies 2 punktą, priežiūros institucija sprendime dėl laikinojo administratoriaus paskyrimo turi nurodyti, kokiems sprendimams priimti ir kokių veiksmų imdamiesi su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovai turi gauti laikinojo administratoriaus pritarimą. Laikinasis administratorius nesutinka su su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovų sprendimais, jeigu jis motyvuotai pagrindžia, kad tokie sprendimai prieštarauja patikimą ir riziką ribojančią su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo veiklą reglamentuojantiems teisės aktams ar dėl kitų priežasčių kelia grėsmę su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo veiklos stabilumui ir patikimumui arba su turtu susietų žetonų turėtojų ar kriptoturto paslaugų teikėjo klientų interesams.
10. Laikinasis administratorius skiriamas ne ilgesniam negu vienų metų laikotarpiui. Išimtiniais atvejais, kai nustatoma, kad laikinojo administratoriaus skyrimo priežast […]
11. Priežiūros institucija, atsižvelgdama į šio straipsnio nuostatas, bet kuriuo metu gali pakeisti sprendimo dėl laikinojo administratoriaus paskyrimo nuostatas, taip pa […]
12. Priežiūros institucija apie pagal šio straipsnio 6 dalies 1 punktą priimtą sprendimą dėl laikinojo administratoriaus paskyrimo arba jo atšaukimo ne vėliau kaip kitą d […]
13. Laikinasis administratorius gali sušaukti su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo visuotinį akcininkų susirinkimą ir nustatyti tokio susirink […]
14. Priežiūros institucija gali reikalauti, kad laikinasis administratorius priežiūros institucijos nustatytais terminais jai teiktų informaciją apie su turtu susietų žet […]
15. Laikinasis administratorius privalo savo funkcijas atlikti apdairiai ir sąžiningai. Laikinasis administratorius negali jam suteiktų teisių panaudoti savo asmeniniams  […]

### xfa00c31484b
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: su

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
8 straipsnis. Seimo nario įgaliojimų nutrūkimas
1. Seimo nario įgaliojimai nutrūksta, kai:
1) pasibaigia įgaliojimų laikas arba susirenka į pirmąjį posėdį pirmalaikiuose rinkimuose išrinktas Seimas;
2) jis miršta;
3) jis atsistatydina rašytiniu pareiškimu;
4) teismas pripažįsta jį neveiksniu;
5) Seimas panaikina jo mandatą apkaltos proceso tvarka;
>>> 6) rinkimai pripažįstami negaliojančiais arba šiurkščiai pažeidžiamas Seimo rinkimų įstatymas;
7) jis išrinkus Europos Parlamento nariu, savivaldybės tarybos nariu ar meru neatsisako Europos Parlamento nario, savivaldybės tarybos nario ar mero mandato, pereina dirbti arba neatsisako darbo, nesuderinamo su Konstitucijos 60 straipsnio 1 dalies ir šio statuto 6 straipsnio 1 dalies reikalavimais.
8) jis netenka Lietuvos Respublikos pilietybės.
2. Seimo nutarimas nutraukti Seimo nario įgaliojimus Konstitucijos 63 straipsnio 7 punkte ir šio straipsnio 1 dalies 7 punkte numatytais pagrindais priimamas daugiau kaip pusės visų Seimo narių balsų dauguma.
ANTRASIS SKIRSNIS
SEIMO NARIO VEIKLA

### 8471a3c04943
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Seimo rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
263 straipsnis. Kontrolės arba tyrimo laikinosios komisijos
>>> ¶1 šio statuto [[63 straipsnyje]] nustatyta tvarka sudaromos iš ne
¶2 mažiau kaip 4 narių ir pirmininko. Komisijos pirmininką skiria
¶3 Seimas.
¶4 Komisija darbui gali pasitelkti atitinkamų sričių
¶5 specialistų.
¶6 Kontrolės arba tyrimo laikinųjų komisijų darbo trukmė - iki
¶7 6 mėnesių.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „63 straipsnis“ in the law today.
Straipsnio „63 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 27).

### 84187dfed327
Tool says: the cited place does not exist in the same law.
Details: „63 straipsnyje“ → Lietuvos Respublikos Seimo statutas 63
Reference: „63 straipsnyje“ at 263 str.

---

## Lietuvos Respublikos viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įstatymas
Citing article, long: the part in question whole, the rest shortened:
9 straipsnis. Viešųjų pirkimų tarnybos kompetencija
1. Viešųjų pirkimų tarnyba, kiek tai susiję su pirkimais, atliekamais gynybos ir saugumo srityje, atlieka šias funkcijas:
1) vykdo šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimų prevenciją, prižiūri, kaip laikomasi šių teisės aktų nuostatų, įskaitant nuostatas dėl pirkimo […]
2) pagal kompetenciją nagrinėja administracinių nusižengimų bylas;
3) tvirtina pirkimų ataskaitų formas ir nustato ataskaitų teikimo reikalavimus, teikia metodinę pagalbą, rengia rekomendacijas ir gaires šio įstatymo taikymo ir įgyvendin […]
4) renka, kaupia ir analizuoja informaciją apie pirkimus, sudarytas pirkimų sutartis, preliminariąsias sutartis ir sutarčių įvykdymo rezultatus, pirkimų ginčus, nustatytu […]
5) analizuoja ir vertina pirkimų sistemą, pastebėjusi jos trūkumų rengia ir už viešųjų pirkimų politikos formavimą atsakingai ministerijai teikia pasiūlymus, kaip ją tobu […]
6) bendradarbiauja su Europos Komisija pirkimų teisės aktų taikymo klausimais;
7) palaiko ryšius su atitinkamomis valstybių narių ir trečiųjų valstybių institucijomis ir tarptautinėmis organizacijomis, kai sprendžiami pirkimo klausimai;
8) tvirtina supaprastintų viešųjų pirkimų (toliau – supaprastintas pirkimas) skelbimų formas ir nustato skelbimų teikimo reikalavimus;
9) rengia ir teikia Europos Komisijai jos nustatytais terminais ir forma statistines prekių, paslaugų ir darbų pirkimo metines ataskaitas ir kitą jos prašomą informaciją;
10) persiunčia Europos Sąjungos oficialiųjų leidinių biurui skelbti perkančiųjų organizacijų skelbimus ir užtikrina perkančiųjų organizacijų perduodamų kitų pranešimų ir  […]
11) teikia Europos Komisijai šio įstatymo 68 straipsnyje nurodytą informaciją apie Europos Sąjungos teisės pažeidimą;
12) administruoja pagal šio įstatymo 38 straipsnio 1 dalį paskelbtą informaciją apie tiekėjus, kurie pirkimo procedūrų metu nuslėpė informaciją ar pateikė melagingą infor […]
13) pagal savo kompetenciją vertina, kaip perkančiojoje organizacijoje vykdomas pirkimų organizavimas ir pirkimų vidaus kontrolės sistema;
14) tvirtina šio įstatymo įgyvendinimo priežiūros vykdymo tvarkos aprašą;
15) atlieka kitas įstatymų ir kitų teisės aktų nustatytas funkcijas.
2. Viešųjų pirkimų tarnyba turi teisę:
1) savarankiškai pasirinkti tikrinimo objektą, būdą, mastą ir laiką;
2) gauti perkančiosios organizacijos, pirkimo komisijos (toliau – komisija) ar jos narių, pirkimo procedūrose dalyvaujančių ekspertų, kitų asmenų su pirkimu susijusių veiksmų ir sprendimų paaiškinimus;
3) pateikti pirkimo dokumentus ir tiekėjų pasiūlymus papildomai ekspertizei;
4) įtarusi šio įstatymo ir kitų su jo įgyvendinimu susijusių teisės aktų pažeidimus ir vadovaudamasi teisingumo ir protingumo kriterijais, įpareigoti juridinį asmenį sustabdyti pirkimą ir (ar) neatlikti kitų veiksmų, kuriais galimai pažeidžiami šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų reikalavimai, iki Viešųjų pirkimų tarnyba pateiks juridinio asmens pateiktų dokumentų ir sprendimų vertinimą;
5) nustačiusi šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimus ir vadovaudamasi teisingumo ir protingumo kriterijais, įpareigoti juridinį asmenį nutraukti pirkimo procedūras, vykdyti pirkimus pagal šį įstatymą, pakeisti ar panaikinti neteisėtus sprendimus ar veiksmus, įskaitant sprendimą ar veiksmą, prekių, paslaugų ar darbų įsigijimui netaikyti šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų reikalavimų, o nustačiusi, kad pirkimo sutartis ar preliminarioji sutartis sudaryta neteisėtai, gindama viešąjį interesą, kreiptis į teismą dėl pirkimo sutarties ar preliminariosios sutarties pripažinimo negaliojančia ir (ar) alternatyvių sankcijų taikymo;
6) šiame įstatyme nustatytais atvejais duoti sutikimą perkančiajai organizacijai atlikti pirkimą neskelbiamų derybų būdu;
7) šį įstatymą pažeidusius asmenis Lietuvos Respublikos įstatymų nustatyta tvarka traukti administracinėn atsakomybėn;
8) nustačiusi šio įstatymo pažeidimus ar galimus Lietuvos Respublikos konkurencijos įstatymo pažeidimus, galimas korupcijos apraiškas ar dokumentų klastojimo atvejus, medžiagą tolesniam tyrimui perduoti teisėsaugos institucijoms, Lietuvos Respublikos konkurencijos tarybai ar kitoms valstybės institucijoms pagal kompetenciją;
9) gauti iš perkančiosios organizacijos ar kitų asmenų informaciją ir dokumentus, reikalingus Viešųjų pirkimų tarnybos funkcijoms atlikti, taip pat laikinai, ne ilgiau kaip 30 dienų, paimti iš perkančiosios organizacijos ar kitų asmenų šių dokumentų originalus, įforminusi tai dokumentų poėmio aktu. Prireikus Viešųjų pirkimų tarnyba gali šį terminą pratęsti dar 30 dienų.
2^1. Skundo padavimas dėl sprendimo, kuriuo juridinis asmuo Viešųjų pirkimų tarnybos įpareigojamas pakeisti ar panaikinti sprendimą ar veiksmą prekių, paslaugų ar darbų į […]
3. Viešųjų pirkimų tarnyba priima sprendimus savarankiškai ir nešališkai. Viešųjų pirkimų tarnyba atsako už savo neteisėtus sprendimus.
>>> 4. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio [[2 dalies 5 punkte]] nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo motyvuoto perkančiosios organizacijos kreipimosi gavimo dienos ir šio sprendimo priėmimo dieną jį paskelbia Centrinėje viešųjų pirkimų informacinėje sistemoje. Jeigu perkančioji organizacija kartu su kreipimusi nepateikia visų būtinų dokumentų, Viešųjų pirkimų tarnyba ne vėliau kaip per 3 darbo dienas nuo perkančiosios organizacijos kreipimosi gavimo dienos gali paprašyti papildomų dokumentų, reikalingų sprendimui priimti, kuriuos perkančioji organizacija turi pateikti ne vėliau kaip per 20 darbo dienų nuo Viešųjų pirkimų tarnybos prašymo gavimo dienos. Perkančiajai organizacijai pateikus motyvuotą prašymą, Viešųjų pirkimų tarnyba šį terminą pratęsia perkančiosios organizacijos nurodytam laikotarpiui. Papildomų dokumentų pateikimo termino pratęsimo atvejų skaičius neribojamas. Viešųjų pirkimų tarnyba sprendimą dėl sutikimo priima ne vėliau kaip per 10 darbo dienų nuo papildomų dokumentų gavimo dienos. Jeigu perkančioji organizacija per nustatytą terminą nepateikia prašomų papildomų dokumentų, Viešųjų pirkimų tarnyba prašymo nenagrinėja, tačiau tai nekliudo perkančiajai organizacijai vėl kreiptis į Viešųjų pirkimų tarnybą su tuo pačiu prašymu dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo. Jeigu per šioje dalyje nustatytą terminą Viešųjų pirkimų tarnyba nepateikia jokio atsakymo, laikoma, kad sutikimas gautas. Kreipimosi dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo tvarką nustato Viešųjų pirkimų tarnyba.
5. Viešųjų pirkimų tarnyba, paskyrusi administracinę nuobaudą perkančiosios organizacijos vadovui ir (ar) darbuotojui, ne vėliau kaip per vieną darbo dieną nuo sprendimo  […]
6. Viešųjų pirkimų tarnyba nenagrinėja skundų ir pranešimų dėl galimų pirkimų ar pirkimo sutarčių vykdymo pažeidimų. Šiuose skunduose ir pranešimuose pateikta informacija […]

Cited place: in the same article, shown above.

OLDER EDITION (2019-02-01) of the cited article:
9 straipsnis. Viešųjų pirkimų tarnybos kompetencija
1. Viešųjų pirkimų tarnyba, kiek tai susiję su pirkimais, atliekamais gynybos ir saugumo srityje, atlieka šias funkcijas:
1) vykdo šio įstatymo ir su jo įgyvendinimu susijusių teisės aktų pažeidimų prevenciją, prižiūri, kaip laikomasi šių teisės aktų reikalavimų, įskaitant šių teisės aktų re […]
2) pagal kompetenciją nagrinėja administracinių nusižengimų bylas;
3) tvirtina pirkimų ataskaitų formas ir nustato ataskaitų teikimo reikalavimus, teikia metodinę pagalbą, rengia rekomendacijas ir gaires šio įstatymo taikymo ir įgyvendin […]
4) renka, kaupia ir analizuoja informaciją apie pirkimus, sudarytas pirkimų sutartis, preliminariąsias sutartis ir sutarčių įvykdymo rezultatus, pirkimų ginčus, nustatytu […]
5) analizuoja ir vertina pirkimų sistemą, pastebėjusi jos trūkumų rengia ir už viešųjų pirkimų politikos formavimą atsakingai ministerijai teikia pasiūlymus, kaip ją tobu […]
6) bendradarbiauja su Europos Komisija pirkimų teisės aktų taikymo klausimais;
7) palaiko ryšius su atitinkamomis valstybių narių ir trečiųjų valstybių institucijomis ir tarptautinėmis organizacijomis, kai sprendžiami pirkimo klausimai;
8) tvirtina supaprastintų viešųjų pirkimų (toliau – supaprastintas pirkimas) skelbimų formas ir nustato skelbimų teikimo reikalavimus;
9) rengia ir teikia Europos Komisijai jos nustatytais terminais ir forma statistines prekių, paslaugų ir darbų pirkimo metines ataskaitas ir kitą jos prašomą informaciją;
10) persiunčia Europos Sąjungos oficialiųjų leidinių biurui skelbti perkančiųjų organizacijų skelbimus ir užtikrina perkančiųjų organizacijų perduodamų kitų pranešimų ir  […]
11) teikia Europos Komisijai šio įstatymo 68 straipsnyje nurodytą informaciją apie Europos Sąjungos teisės pažeidimą;
12) administruoja pagal šio įstatymo 55 straipsnio 1 dalį perkančiųjų organizacijų paskelbtą informaciją apie pirkimo sutarties neįvykdžiusius ar netinkamai ją įvykdžiusi […]
13) atlieka kitas įstatymų ir kitų teisės aktų nustatytas funkcijas.
2. Viešųjų pirkimų tarnyba turi teisę:
1) savarankiškai pasirinkti tikrinimo objektą, būdą, mastą ir laiką;
2) gauti perkančiosios organizacijos, pirkimo komisijos (toliau – komisija) ar jos narių, pirkimo procedūrose dalyvaujančių ekspertų, kitų asmenų su pirkimu susijusių veiksmų ir sprendimų paaiškinimus;
3) pateikti pirkimo dokumentus ir tiekėjų pasiūlymus papildomai ekspertizei;
4) įtarusi šio įstatymo ir kitų su jo įgyvendinimu susijusių teisės aktų pažeidimus ir vadovaudamasi teisingumo ir protingumo kriterijais, įpareigoti perkančiąją organizaciją sustabdyti pirkimo procedūras, kol Viešųjų pirkimų tarnyba pateiks perkančiosios organizacijos pateiktų dokumentų ir sprendimų vertinimą, o nustačiusi šiuos pažeidimus – įpareigoti perkančiąją organizaciją nutraukti pirkimo procedūras, pakeisti ar panaikinti neteisėtus sprendimus ar veiksmus;
5) šiame įstatyme nustatytais atvejais duoti sutikimą perkančiajai organizacijai atlikti pirkimą neskelbiamų derybų būdu;
6) šį įstatymą pažeidusius asmenis Lietuvos Respublikos įstatymų nustatyta tvarka traukti administracinėn atsakomybėn;
7) nustačiusi šio įstatymo pažeidimus ar galimus Lietuvos Respublikos konkurencijos įstatymo pažeidimus, galimas korupcijos apraiškas ar dokumentų klastojimo atvejus, medžiagą tolesniam tyrimui perduoti teisėsaugos institucijoms, Lietuvos Respublikos konkurencijos tarybai ar kitoms valstybės institucijoms pagal kompetenciją;
8) nustačiusi šio įstatymo ir kitų su jo įgyvendinimu susijusių teisės aktų pažeidimus, gindama viešąjį interesą, ypač gynybos ir (arba) saugumo interesą, kreiptis į teismą dėl pirkimo sutarties pripažinimo negaliojančia ir (arba) alternatyvių sankcijų taikymo;
9) gauti iš perkančiosios organizacijos ar kitų asmenų su pirkimais ir pirkimo sutarties vykdymu susijusią informaciją ir dokumentus, reikalingus Viešųjų pirkimų tarnybos funkcijoms atlikti, taip pat laikinai, ne ilgiau kaip 30 dienų, paimti iš perkančiosios organizacijos ar kitų asmenų šių dokumentų originalus, įforminusi tai dokumentų poėmio aktu. Prireikus Viešųjų pirkimų tarnyba gali šį terminą pratęsti dar 30 dienų.
3. Viešųjų pirkimų tarnyba priima sprendimus savarankiškai ir nešališkai. Viešųjų pirkimų tarnyba atsako už savo neteisėtus sprendimus.
4. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo motyvuoto perkančiosios organizac […]
5. Viešųjų pirkimų tarnyba, paskyrusi administracinę nuobaudą perkančiosios organizacijos vadovui ir (ar) darbuotojui, ne vėliau kaip per vieną darbo dieną nuo sprendimo  […]
6. Viešųjų pirkimų tarnyba nenagrinėja skundų ir pranešimų dėl galimų pirkimų ar pirkimo sutarčių vykdymo pažeidimų. Šiuose skunduose ir pranešimuose pateikta informacija […]

OLDER EDITION (2019-02-01) of the citing provision (9 str. 4 d.):
4. Viešųjų pirkimų tarnyba sprendimą dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo priima ne vėliau kaip per 10 darbo dienų nuo motyvuoto perkančiosios organizacijos kreipimosi gavimo dienos ir šio sprendimo priėmimo dieną jį paskelbia Centrinėje viešųjų pirkimų informacinėje sistemoje. Jeigu perkančioji organizacija kartu su kreipimusi nepateikia visų būtinų dokumentų, Viešųjų pirkimų tarnyba ne vėliau kaip per 3 darbo dienas nuo perkančiosios organizacijos kreipimosi gavimo dienos gali paprašyti papildomų dokumentų, reikalingų sprendimui priimti, kuriuos perkančioji organizacija turi pateikti ne vėliau kaip per 20 darbo dienų nuo Viešųjų pirkimų tarnybos prašymo gavimo dienos. Perkančiajai organizacijai pateikus motyvuotą prašymą, Viešųjų pirkimų tarnyba šį terminą pratęsia perkančiosios organizacijos nurodytam laikotarpiui. Papildomų dokumentų pateikimo termino pratęsimo atvejų skaičius neribojamas. Viešųjų pirkimų tarnyba sprendimą dėl sutikimo priima ne vėliau kaip per 10 darbo dienų nuo papildomų dokumentų gavimo dienos. Jeigu perkančioji organizacija per nustatytą terminą nepateikia prašomų papildomų dokumentų, Viešųjų pirkimų tarnyba prašymo nenagrinėja, tačiau tai nekliudo perkančiajai organizacijai vėl kreiptis į Viešųjų pirkimų tarnybą su tuo pačiu prašymu dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo. Jeigu per šioje dalyje nustatytą terminą Viešųjų pirkimų tarnyba nepateikia jokio atsakymo, laikoma, kad sutikimas gautas. Kreipimosi dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo tvarką nustato Viešųjų pirkimų tarnyba.

### 3912f1ff7123
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 5 punkte“ veda į  viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įsta 9 str. 2 d. 5 p., bet tekstas, kuris ten buvo 2019-02-01 redakcijoje, dabar yra 9 str. 2 d. 6 p.
Reference: „2 dalies 5 punkte“ at 9 str. 4 d.

### cf984a71580d
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 5 punkte“ veda į  viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įsta 9 str. 2 d. 5 p., bet tekstas, kuris ten buvo 2019-02-01 redakcijoje, dabar yra 9 str. 2 d. 6 p.
Reference: „2 dalies 5 punkte“ at 9 str. 4 d.

### d5cec63ab61b
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 5 punkte“ veda į  viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įsta 9 str. 2 d. 5 p., bet tekstas, kuris ten buvo 2019-02-01 redakcijoje, dabar yra 9 str. 2 d. 6 p.
Reference: „2 dalies 5 punkte“ at 9 str. 4 d.

---

## Lietuvos Respublikos specialiųjų tyrimų tarnybos įstatymas
Citing article, whole:
65 straipsnis. Šiame skyriuje nurodytų socialinių garantijų finansavimo šaltiniai
>>> ¶1 Šiame skyriuje nurodytoms socialinėms garantijoms, išskyrus šio įstatymo 62 straipsnio 1 ir 3 dalyse, [[63 straipsnio 1 ir 3 dalyse]] nurodytų sveikatos priežiūros paslaugų teikimą, įgyvendinti naudojami Specialiųjų tyrimų tarnybai skiriami valstybės biudžeto asignavimai.
¶2 XIII SKYRIUS
¶3 ŠAUNAMŲJŲ GINKLŲ IR KITŲ PRIEVARTOS PRIEMONIŲ NAUDOJIMAS

Cited law (Lietuvos Respublikos specialiųjų tyrimų tarnybos įstatymas), 63 straipsnis today:
63 straipsnis. Pareigūnams teikiama pagalba
1. Pareigūnui, vykdžiusiam pavestas funkcijas ir viršijusiam tarnybinės rizikos ribas, ir tuo padariusiam nusikalstamą veiką ar administracinį nusižengimą arba nukentėjusiam atliekant tarnybines funkcijas ar dėl tarnybos, iš Specialiųjų tyrimų tarnybai skirtų lėšų gali būti kompensuojamos teisinių paslaugų išlaidos ar jų dalis. Kompensaciją skiria Specialiųjų tyrimų tarnybos direktorius.
2. Pareigūnams, kurių materialinė būklė tapo sunki dėl ligos, šeimos nario ligos ar mirties, stichinės nelaimės, turto netekimo, taip pat kitais ypatingais atvejais gali būti skiriama iki 5 minimaliųjų mėnesinių algų dydžio pašalpa. Pareigūno, kuris mirė dėl priežasčių, nesusijusių su tarnyba, šeimos nariams gali būti skiriama iki 5 minimaliųjų mėnesinių algų dydžio pašalpa. Pašalpa mokama iš Specialiųjų tyrimų tarnybai skirtų lėšų.

### 34494b372c95
Tool says: the cited place does not exist in the same law.
Details: „63 straipsnio 1 ir 3 dalyse“ → Lietuvos Respublikos specialiųjų tyrimų tarnybos įstatymas 63 str. 3 d.
Reference: „63 straipsnio 1 ir 3 dalyse“ at 65 str. 1 d.

---

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 9 dalis.
2. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 10 dalis.
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Polit […]
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti  […]
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių or […]
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
>>> 15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gauti esamus ir buvusius politinių organizacijų narių duomenis, išskyrus fizinio asmens asmens kodą, deklaruotos gyvenamosios vietos adresą ir duomenis apie fizinio asmens neveiksnumą politinės veiklos srityje arba civilinio veiksnumo apribojimą politinės veiklos srityje.“
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos p […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 38 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 ir 38 straipsnių pakeitimo įstatymas

### x088ac9e7c5c
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: asmens

### x019dad4dbc2
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2022-08-31 ankstesnis už priėmimo datą 2022-09-15 | limit: 2022-08-31, adopted: 2022-09-15

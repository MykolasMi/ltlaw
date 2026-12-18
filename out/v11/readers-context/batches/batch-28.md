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

## Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
51 straipsnis. Informacijos pateikimas kitoms Europos Sąjungos valstybėms narėms, Europos bankininkystės institucijai ir Europos Komisijai
1. Finansinių nusikaltimų tyrimo tarnyba informuoja Europos Komisiją apie:
1) šio įstatymo taikymą šio įstatymo 2 straipsnio 10 dalies 2 punkte nurodytiems subjektams;
2) statistinę informaciją, susijusią su pinigų plovimo ir (ar) teroristų finansavimo prevencijos priemonių įgyvendinimu ir pinigų plovimo ir (ar) teroristų finansavimo prevencijos sistemos veiksmingumu, įskaitant metinę šio įstatymo 28 straipsnio 6 dalyje nurodytą statistinę informaciją;
3) valstybės informacines sistemas ir registrus, kuriuose kaupiami duomenys apie juridinių asmenų dalyvius;
4) Finansinės žvalgybos padalinio („Egmont“ grupė) pavadinimą ir adresą;
5) taikomas sustiprintas kliento tapatybės nustatymo priemones pagal šio įstatymo 14 straipsnio 4^2 dalį ir procedūras, taikomas pagal šio įstatymo 14^1 straipsnį;
>>> 6) pagal šio įstatymo [[25 straipsnio 3 dalį]] pateiktą informaciją apie patikos paslaugų teikėjų skaičių ir jų ypatumus;
7) priežiūros institucijų pavadinimus, adresus, kontaktinius duomenis (telefonų numerius, elektroninio pašto adresus).
2. Vyriausybė ar jos įgaliota institucija, laikydamasi Reglamento (ES) Nr. 1093/2010 nuostatų, informuoja Europos bankininkystės instituciją apie finansų įstaigoms taikyt […]
3. Vyriausybė ar jos įgaliota institucija informuoja kitas Europos Sąjungos valstybes nares, Europos Komisiją ir, laikydamasi Reglamento (ES) Nr. 1093/2010 nuostatų, – Eu […]
1) trečiosios valstybės teisės aktai neleidžia taikyti šio įstatymo 22 straipsnio 4 dalyje nustatytų reikalavimų, atsižvelgus į visus teisinius apribojimus, kurie gali tr […]
2) pagal šio įstatymo 27 straipsnį paskiriama nacionalinius veiksmus koordinuojanti institucija.
4. Vyriausybės įgaliotos institucijos organizuoja statistinės informacijos apie pagal šio įstatymo 5^1 straipsnį pateiktus prašymus ir valstybės informacinėms sistemoms a […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Lietuvos Respublikos
pinigų plovimo ir teroristų finansavimo
prevencijos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. rugsėjo 16 d. Europos Parlamento ir Tarybos direktyva 2009/110/EB dėl elektroninių pinigų įstaigų steigimosi, veiklos ir riziką ribojančios priežiūros, iš dali […]
2. Neteko galios nuo 2024-12-30
Punkto naikinimas:
3. 2015 m. gegužės 20 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/849 dėl finansų sistemos naudojimo pinigų plovimui ir teroristų finansavimui prevencijos, kuria […]
4. 2018 m. gegužės 7 d. Europos Komisijos deleguotasis reglamentas (ES) 2018/1108, kuriuo Europos Parlamento ir Tarybos direktyva (ES) 2015/849 papildoma elektroninių pin […]
5. 2018 m. spalio 23 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1672 dėl į Sąjungą įvežamų arba iš jos išvežamų grynųjų pinigų kontrolės, kuriuo panaikinamas  […]
6. 2019 m. birželio 20 d. Europos Parlamento ir Tarybos direktyva (ES) 2019/1153, kuria nustatomos taisyklės dėl paprastesnio finansinės ir kitos informacijos naudojimo t […]
7. 2023 m. gegužės 31 d. Europos Parlamento ir Tarybos reglamentas (ES) 2023/1113 dėl informacijos, teikiamos pervedant lėšas ir tam tikrą kriptoturtą, kuriuo iš dalies k […]
8. 2024 m. gegužės 31 d. Europos Parlamento ir Tarybos reglamentas (ES) 2024/1620, kuriuo įsteigiama Kovos su pinigų plovimu ir teroristų finansavimu institucija ir iš da […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Nauja įstatymo redakcija
2.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 2, 12 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2001 m. liepos 1 d.
4.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Įstatymas įsigalioja nuo 2002 m. balandžio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2002 m. balandžio 1 d.
Nauja įstatymo redakcija
6.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 5 IR 6 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja kartu su Lietuvos Respublikos baudžiamuoju kodeksu (Žin., 2000, Nr. 89-2741) ir Lietuvos Respublikos baudžiamojo proceso kodeksu (Žin., 2002, Nr. […]
7.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
8.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis Įstatymas, išskyrus 3 straipsnį, įsigalioja nuo 2004 m. sausio 1 d.
Nauja įstatymo redakcija nuo 2004 m. sausio 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 14 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2004 m. gegužės 1 d.
10.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO 14 STRAIPSNIO PAKEITIMO IR ĮSTATYMO PRIEDO PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 4 straipsnį, įsigalioja nuo 2007 m. birželio 15 d.
11.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO PREVENCIJOS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Nauja įstatymo redakcija (keistas įstatymo pavadinimas)
Šio įstatymo 1 straipsniu išdėstyto Pinigų plovimo ir teroristų finansavimo prevencijos įstatymo 9–11 straipsnių nuostatas finansų įstaigos ir kiti subjektai taiko ir šio […]
Šio įstatymo 1 straipsnyje išdėstyto Pinigų plovimo ir teroristų finansavimo prevencijos įstatymo 9 straipsnio 4 dalis ir 16 straipsnio 5 dalis įsigalioja 2008 m. birželi […]
12.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 2, 4 STRAIPSNIŲ PAKEITIMO IR PRIEDO PAPILDYMO ĮSTATYMAS
13.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 2, 4, 9 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
14.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 2, 11, 13, 14, 23 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 6 straipsnio 2 dalį, įsigalioja 2011 m. liepos 1 d.
15.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 2, 10 IR 18 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 3 straipsnis įsigalioja 2011 m. liepos 1 d.
16.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 3, 4, 7 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012-01-01.
17.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 2, 4, 10 STRAIPSNIŲ PAKEITIMO IR PRIEDO PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
18.
Lietuvos Respublikos Seimas, Įstatymas
PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO 2, 5, 11, 13, 23 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
19.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO NR. VIII-275 2, 5, 7, 9, 10, 11, 14, 16, 17, 18, 19, 20 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO […]
Šis įstatymas, išskyrus šio straipsnio 3 dalį, įsigalioja 2014 m. rugsėjo 1 d.
20.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PINIGŲ PLOVIMO IR TERORISTŲ FINANSAVIMO PREVENCIJOS ĮSTATYMO NR. VIII-275 2 IR 4 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. lapkričio 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 22 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2 ir 4 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2 ir 14 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 15 ir 25 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 19, 20, 21, 22, 23, 24, 25, 2 […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 10 ir 11 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 7, 11, 14, 15, 16, 22, 25-2, 51 straipsnių ir priedo pakeitimo ir Įstaty […]
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 25-2 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 3 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 5, 24, 48, 51 straipsnių ir priedo pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 4, 11, 14, 15, 36 straipsnių pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 12 ir 25-2 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 9, 25 straipsnių pakeitimo ir Įstatymo papildymo 25-3 straipsniu įstatym […]
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 4, 11, 14, 15, 36 straipsnių pakeitimo įstatymo Nr. XIV-831 7 straipsnio […]
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 32 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 9, 10, 11, 15, 16, 21, 22, 23, 25, 29, 36, 39, 40, 48, 49 straipsnių pak […]
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 9, 25 straipsnių pakeitimo ir įstatymo papildymo 25-3 straipsniu įstatym […]
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 4, 7, 9, 14, 19, 20, 22, 25, 29, 36, 49, 51 straipsnių, priedo pakeitimo […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 4, 7, 9, 14, 19, 20, 22, 25, 29, 36, 49, 51 straipsnių, priedo pakeitimo […]
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 2, 4, 5, 6, 7, 8, 9, 10, 15, 22, 23, 26, 27, 28, 29, 39, 40, 42 straipsnių  […]
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo Nr. VIII-275 42 straipsnio pakeitimo įstatymas

Cited law (Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas), 25 straipsnis today:
25 straipsnis. Reikalavimai juridiniams asmenims ir asmenims, susijusiems su patikos ar bendrovių, mokesčių konsultavimo paslaugų teikėjais ir nekilnojamojo turto agentais (brokeriais)
1. Visi Lietuvos Respublikoje įsteigti juridiniai asmenys, išskyrus juridinius asmenis, kurių vienintelė dalyvė yra valstybė ar savivaldybė, privalo gauti, atnaujinti ir saugoti tikslią informaciją apie savo naudos gavėjus – naudos gavėjo vardą, pavardę, gimimo datą, asmens kodą, valstybę, kuri išdavė asmens tapatybę patvirtinantį dokumentą, gyvenamąją vietą, jo turimas nuosavybės teises ir apimtį (akcijų skaičių procentais, balsavimo teisių skaičių procentais) arba kitokios kontrolės teises (valdybos pirmininkas, valdybos narys, vadovas, vyresnysis vadovas, kitos pareigos, perleistų balsavimo teisių skaičius procentais) – ir šią informaciją ne vėliau kaip per 10 dienų nuo duomenų pasikeitimo pateikti Juridinių asmenų dalyvių informacinės sistemos (JADIS) tvarkytojui šios informacinės sistemos nuostatuose nustatyta tvarka. Jeigu valstybė ar savivaldybė yra vienas iš juridinio asmens dalyvių, šioje dalyje nurodyta informacija Juridinių asmenų dalyvių informacinės sistemos (JADIS) tvarkytojui teikiama tik apie kitus to juridinio asmens naudos gavėjus. Ši nuostata taikoma patikos paslaugų teikėjams tais atvejais, kai vienintelis patikėtinis ar asmuo, einantis lygiavertes pareigas, yra įsteigtas ar gyvena Lietuvos Respublikoje arba patikos tikslais turi verslo santykių ar nekilnojamojo turto tik Lietuvos Respublikoje. Jeigu patikėtiniai ar asmenys, einantys lygiavertes pareigas, yra įsteigti ar gyvena keliose Europos Sąjungos valstybėse narėse arba patikos tikslais turi verslo santykių ar nekilnojamojo turto keliose Europos Sąjungos valstybėse narėse, patikos paslaugų teikėjas šioje dalyje nustatytą informaciją privalo pateikti Juridinių asmenų dalyvių informacinės sistemos (JADIS) tvarkytojui, išskyrus atvejus, kai informaciją apie savo naudos gavėjus jis pateikė kitos Europos Sąjungos valstybės narės informacijos apie tikruosius savininkus registrui.
2. Naudos gavėjai privalo atskleisti šio straipsnio 1 dalyje nustatytą informaciją apie save juridinio asmens atstovui, vykdančiam šio straipsnio 1 dalyje nustatytą įpareigojimą.
3. Juridinis asmuo, pradėjęs vykdyti patikos ar bendrovių steigimo, administravimo, nekilnojamojo turto agento (brokerio), mokesčių konsultavimo paslaugų teikėjo veiklą ar ją nutraukęs, ne vėliau kaip per 5 darbo dienas nuo veiklos pradžios ar pabaigos privalo informuoti Juridinių asmenų registro tvarkytoją apie patikos ar bendrovių steigimo, administravimo, nekilnojamojo turto agento (brokerio), mokesčių konsultavimo paslaugų teikėjo veiklos vykdymą ar tokios veiklos vykdymo pabaigą. Fizinis asmuo, pradėjęs vykdyti patikos ar bendrovių steigimo, administravimo, nekilnojamojo turto agento (brokerio), mokesčių konsultavimo paslaugų teikėjo veiklą ar ją nutraukęs, ne vėliau kaip per 5 darbo dienas nuo veiklos pradžios ar pabaigos Valstybinės mokesčių inspekcijos viršininko nustatyta tvarka privalo informuoti Valstybinę mokesčių inspekciją apie patikos ar bendrovių steigimo, administravimo, nekilnojamojo turto agento (brokerio), mokesčių konsultavimo paslaugų teikėjo veiklos vykdymą ar tokios veiklos vykdymo pabaigą. Pateikdamas šią informaciją, patikos ar bendrovių steigimo, administravimo nekilnojamojo turto agento (brokerio), mokesčių konsultavimo paslaugų teikėjas patvirtina, kad jis pats ar jo valdymo ar priežiūros organų nariai ir naudos gavėjai yra susipažinę su pinigų plovimą ir teroristų finansavimo prevenciją reglamentuojančiais teisės aktais ir atitinka jų reikalavimus.
4. Patikos ar bendrovių steigimo, administravimo, mokesčių konsultavimo paslaugų teikėju, nekilnojamojo turto agentu (brokeriu), juridinio asmens, kuris vykdo patikos ar bendrovių steigimo, administravimo, mokesčių konsultavimo paslaugų teikėjo, nekilnojamojo turto agento (brokerio) veiklą, valdymo ar priežiūros organų nariu arba tokių asmenų naudos gavėju negali būti fizinis asmuo, kuris yra:
1) pripažintas kaltu padaręs Lietuvos Respublikos baudžiamajame kodekse numatytą sunkų arba labai sunkų nusikaltimą ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 8 metai;
2) pripažintas kaltu padaręs Baudžiamajame kodekse numatytą nesunkų arba apysunkį nusikaltimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, valstybės tarnybai ir viešiesiems interesams, visuomenės saugumui ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 5 metai;
3) pripažintas kaltu padaręs kitą, negu nurodyta šios dalies 1 ir 2 punktuose, Baudžiamajame kodekse arba kitų valstybių baudžiamuosiuose įstatymuose numatytą nusikalstamą veiką ir nuo bausmės atlikimo, bausmės vykdymo atidėjimo ar atleidimo nuo bausmės atlikimo dienos nepraėjo 3 metai.

OLDER EDITION (2024-12-30) of the cited article:
25 straipsnis. Reikalavimai juridiniams asmenims ir asmenims, susijusiems su patikos, virtualiųjų valiutų keityklų, depozitinių virtualiųjų valiutų piniginių operatorių ar bendrovių, mokesčių konsultavimo paslaugų teikėjais ir nekilnojamojo turto agentais (brokeriais)
1. Visi Lietuvos Respublikoje įsteigti juridiniai asmenys, išskyrus juridinius asmenis, kurių vienintelis dalyvis yra valstybė ar savivaldybė, privalo gauti, atnaujinti i […]
1^1. Naudos gavėjai privalo atskleisti šio straipsnio 1 dalyje nustatytą informaciją apie save juridinio asmens atstovui, vykdančiam šio straipsnio 1 dalyje nustatytą įpa […]
2. Juridinis asmuo, pradėjęs vykdyti patikos ar bendrovių steigimo, administravimo, nekilnojamojo turto agento (brokerio), mokesčių konsultavimo paslaugų teikėjo veiklą a […]
3. Patikos ar bendrovių steigimo, administravimo, mokesčių konsultavimo paslaugų teikėju, nekilnojamojo turto agentu (brokeriu), juridinio asmens, kuris vykdo patikos ar bendrovių steigimo, administravimo, mokesčių konsultavimo paslaugų teikėjo, nekilnojamojo turto agento (brokerio) veiklą, valdymo ar priežiūros organų nariu arba tokių asmenų naudos gavėju negali būti fizinis asmuo, kuris yra:
1) pripažintas kaltu padaręs Lietuvos Respublikos baudžiamajame kodekse numatytą sunkų arba labai sunkų nusikaltimą ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 8 metai;
2) pripažintas kaltu padaręs Baudžiamajame kodekse numatytą nesunkų arba apysunkį nusikaltimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, valstybės tarnybai ir viešiesiems interesams, visuomenės saugumui ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 5 metai;
3) pripažintas kaltu padaręs kitą, negu nurodyta šios dalies 1 ir 2 punktuose, Baudžiamajame kodekse arba kitų valstybių baudžiamuosiuose įstatymuose numatytą nusikalstamą veiką ir nuo bausmės atlikimo, bausmės vykdymo atidėjimo ar atleidimo nuo bausmės atlikimo dienos nepraėjo 3 metai.
3^1. Virtualiųjų valiutų keityklos operatoriaus ir depozitinių virtualiųjų valiutų piniginių operatoriaus valdymo, priežiūros organų nariu, naudos gavėju negali būti fizi […]
1) pripažintas kaltu padaręs Baudžiamajame kodekse numatytą sunkų arba labai sunkų nusikaltimą ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų v […]
2) pripažintas kaltu padaręs Baudžiamajame kodekse numatytą nesunkų arba apysunkį nusikaltimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo […]
3) pripažintas kaltu padaręs kitą, negu nurodyta šios dalies 1 ir 2 punktuose, Baudžiamajame kodekse arba kitų valstybių baudžiamuosiuose įstatymuose numatytą nusikalstam […]
4. Juridinis asmuo ir Lietuvos Respublikoje įsteigtas Europos Sąjungos valstybės narės ar užsienio valstybės juridinio asmens filialas, pradėjęs vykdyti virtualiųjų valiu […]
5. Juridinis asmuo arba Lietuvos Respublikoje įsteigtas Europos Sąjungos valstybės narės ar užsienio valstybės juridinio asmens filialas, pradėjęs vykdyti virtualiųjų val […]
6. Lietuvos Respublikoje įsteigtas juridinis asmuo, ketinantis vykdyti ar vykdantis virtualiųjų valiutų keityklos operatoriaus ir (ar) depozitinių virtualiųjų valiutų pin […]
1) akcinė bendrovė arba uždaroji akcinė bendrovė:
a) turėti įregistruotą ir apmokėtą ne mažesnį kaip 125 000 eurų įstatinį kapitalą ir nuolat palaikyti ne mažesnį kaip 125 000 eurų dydžio nuosavą kapitalą;
b) steigimo ir įstatinio kapitalo didinimo metu įstatinį kapitalą formuojančias lėšas turi įnešti į sąskaitą Lietuvos Respublikos kredito įstaigoje arba Europos Sąjungos  […]
2) kitos teisinės formos Lietuvos Respublikoje įsteigtas juridinis asmuo arba Europos Sąjungos valstybės narės ar užsienio valstybės juridinio asmens filialas – visą veik […]
7. Pagal šio įstatymo 22 straipsnio 1 dalį paskirti virtualiųjų valiutų keityklos operatoriaus ir (ar) depozitinių virtualiųjų valiutų piniginių operatoriaus vadovaujanti […]
8. Virtualiųjų valiutų keityklos operatorius ir (ar) depozitinių virtualiųjų valiutų piniginių operatorius privalo nevykdyti veiklos ir neteikti paslaugų kitoje valstybėj […]

OLDER EDITION (2024-12-30) of the citing provision (51 str. 1 d. 6 p.):
1. Finansinių nusikaltimų tyrimo tarnyba informuoja Europos Komisiją apie:
1) šio įstatymo taikymą šio įstatymo 2 straipsnio 10 dalies 2 punkte nurodytiems subjektams;
2) statistinę informaciją, susijusią su pinigų plovimo ir (ar) teroristų finansavimo prevencijos priemonių įgyvendinimu ir pinigų plovimo ir (ar) teroristų finansavimo prevencijos sistemos veiksmingumu, įskaitant metinę šio įstatymo 28 straipsnio 6 dalyje nurodytą statistinę informaciją;
3) valstybės informacines sistemas ir registrus, kuriuose kaupiami duomenys apie juridinių asmenų dalyvius;
4) Finansinės žvalgybos padalinio („Egmont“ grupė) pavadinimą ir adresą;
5) taikomas sustiprintas kliento tapatybės nustatymo priemones pagal šio įstatymo 14 straipsnio 4^2 dalį ir procedūras, taikomas pagal šio įstatymo 14^1 straipsnį;
6) pagal šio įstatymo 25 straipsnio 3 dalį pateiktą informaciją apie patikos paslaugų teikėjų skaičių ir jų ypatumus;
7) priežiūros institucijų pavadinimus, adresus, kontaktinius duomenis (telefonų numerius, elektroninio pašto adresus).

### 432d7bba56f3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „25 straipsnio 3 dalį“ veda į  pinigų plovimo ir teroristų finansavimo prevencijos įstatym 25 str. 3 d., bet tekstas, kuris ten buvo 2024-12-30 redakcijoje, dabar yra 25 str. 4 d.
Reference: „25 straipsnio 3 dalį“ at 51 str. 1 d. 6 p.

---

## Lietuvos Respublikos bankrutuojančių įmonių įsisenėjusių skolų biudžetui įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Taikyti Lietuvos Respublikos įsisenėjusių skolų biudžetui įstatymą (Žin., 1996, Nr. 28-670) bankrutuojančioms įmonėms, gaminančioms mokslui imlią ir techniškai sudėtingą produkciją, pagal Vyriausybės patvirtintą sąrašą.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### cb75ec73d0e7
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1996-12-01: Lietuvos Respublikos įsisenėjusių skolų biudžetui įstatymas
Register: the cited law is not in force since 1996-12-01.

---

## Lietuvos Respublikos strateginių prekių kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
10 straipsnis. Atsisakymas išduoti licencijas ir leidimus, licencijų ir leidimų galiojimo sustabdymas, licencijų ir leidimų galiojimo sustabdymo panaikinimas ir šio galiojimo panaikinimas
1. Licencija ar leidimas neišduodami, jeigu:
1) jų išdavimas prieštarauja Lietuvos Respublikos tarptautinėms sutartims, sankcijoms, įgyvendinamoms pagal Lietuvos Respublikos ekonominių ir kitų tarptautinių sankcijų  […]
2) fiziniam asmeniui, juridinio asmens kontroliuojančiam asmeniui ar juridinio asmens administracijos vadovui yra įsiteisėjęs apkaltinamasis teismo nuosprendis ir nėra iš […]
3) yra aplinkybių, susijusių su strateginių prekių galutinio panaudojimo ar nukreipimo rizika, galimybių panaudoti strategines prekes masinio naikinimo ginklų gamybai riz […]
4) eksportuotojas, importuotojas, tiekėjas, gavėjas ar tarpininkas Ekonomikos ir inovacijų ministerijai pateikia klaidinančią informaciją, klaidingus duomenis;
5) fizinis asmuo, juridinis asmuo, užsienio juridinių asmenų ar kitų organizacijų filialas Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymo nustatyta t […]
6) fizinis arba juridinis asmuo, juridinio asmens kontroliuojantis asmuo ar juridinio asmens administracijos vadovas per pastaruosius 5 metus yra pažeidęs sankcijas, įgyv […]
7) fiziniam asmeniui, juridinio asmens kontroliuojančiam asmeniui ar juridinio asmens administracijos vadovui yra įsiteisėjęs apkaltinamasis teismo nuosprendis ir nėra iš […]
8) turima informacijos apie riziką didinančius ar grėsmę nacionaliniam saugumui keliančius fizinio arba juridinio asmens ryšius su užsienio valstybių institucijomis ar tų […]
9) turima informacijos apie riziką didinančias ar grėsmę nacionaliniam saugumui keliančias fizinio arba juridinio asmens sąsajas su organizuotomis grupėmis, užsienio vals […]
10) juridiniam asmeniui yra įsiteisėjęs apkaltinamasis teismo nuosprendis dėl šios dalies 2 ir (ar) 7 punktuose nurodytų nusikalstamų veikų ir yra bent viena iš šių sąlyg […]
a) šis juridinis asmuo yra nebaigęs atlikti bausmės už nusikaltimą, pagal Baudžiamąjį kodeksą priskiriamą neatsargiems nusikaltimams;
b) po šio juridinio asmens bausmės už nusikaltimą, pagal Baudžiamąjį kodeksą priskiriamą nesunkiems arba apysunkiams nusikaltimams, atlikimo arba atleidimo nuo šios bausm […]
c) po šio juridinio asmens bausmės už nusikaltimą, pagal Baudžiamąjį kodeksą priskiriamą sunkiems nusikaltimams, atlikimo arba atleidimo nuo šios bausmės dienos nėra praė […]
d) po šio juridinio asmens bausmės už nusikaltimą, pagal Baudžiamąjį kodeksą priskiriamą labai sunkiems nusikaltimams, atlikimo arba atleidimo nuo šios bausmės dienos nėr […]
2. Licencijos ar leidimo galiojimas sustabdomas, jeigu:
1) strateginių prekių kontrolę vykdančios valstybės institucijos ar įstaigos gauna informacijos, kad eksportuotojas, importuotojas, tiekėjas, gavėjas, tarpininkas ar tech […]
2) strateginių prekių kontrolę vykdančios valstybės institucijos ar įstaigos gauna informacijos, kad eksportuotojas, importuotojas, tiekėjas, gavėjas, tarpininkas ar tech […]
3) strateginių prekių kontrolę atliekančios valstybės institucijos ar įstaigos gauna kitokios, negu deklaruota, informacijos, susijusios su strateginių prekių galutiniu p […]
4) gali būti pažeisti Lietuvos Respublikos užsienio politikos, nacionalinio saugumo interesai;
5) importuojančioje valstybėje yra kilęs politinis ir karinis konfliktas;
6) strateginių prekių kontrolę vykdančios valstybės institucijos ar įstaigos gauna informacijos, kad fizinis asmuo, juridinis asmuo, užsienio juridinių asmenų ar kitų org […]
7) strateginių prekių kontrolę vykdančios valstybės institucijos ar įstaigos gauna informacijos, kad fizinis ar juridinis asmuo, juridinio asmens kontroliuojantis asmuo a […]
8) valstybei, į kurią numatyta eksportuoti strategines prekes, pradėtos taikyti tarptautinės sankcijos, įgyvendinamos pagal Ekonominių ir kitų tarptautinių sankcijų įgyve […]
9) strateginių prekių kontrolę vykdančios valstybės institucijos ar įstaigos gauna susijusios su licencija ar leidimu informacijos, kad atliekamas ikiteisminis tyrimas dė […]
3. Licencijos ar leidimo galiojimo sustabdymas panaikinamas, jeigu per Ekonomikos ir inovacijų ministerijos nustatytą terminą, kuris negali būti trumpesnis kaip 60 darbo dienų, išnyksta arba pašalinamos licencijos galiojimo sustabdymą lėmusios aplinkybės.
4. Licencijos ar leidimo galiojimas panaikinamas, jeigu:
>>> 1) licencijos ar leidimo galiojimo sustabdymą lėmusios aplinkybės, susijusios su gauta informacija arba kitomis šio straipsnio [[3 dalies 1, 4, 5 ir 8 punktuose]] paminėtomis aplinkybėmis, nepašalinamos arba neišnyksta per Ekonomikos ir inovacijų ministerijos nustatytą terminą;
2) fizinio arba juridinio asmens, įmonę kontroliuojančio asmens ar administracijos vadovo atžvilgiu yra įsiteisėjęs apkaltinamasis teismo nuosprendis dėl nusikalstamų veikų, nurodytų šio straipsnio 1 dalies 2 ir 7 punktuose;
3) licenciją ar leidimą turinti įmonė pasibaigė dėl reorganizavimo ar likvidavimo;
4) licencijos ar leidimo turėtojas – fizinis asmuo – pripažįstamas neveiksniu atitinkamoje srityje, miršta arba pripažįstamas mirusiu arba nežinia kur esančiu.
III SKYRIUS
DUOMENŲ APIE STRATEGINES PREKES PATEIKIMAS, KAUPIMAS, APSKAITA, KEITIMASIS INFORMACIJA ir kontrolės priemonės

Cited place: in the same article, shown above.

### f5ba931d26db
Tool says: the cited place does not exist in the same law.
Details: „3 dalies 1, 4, 5 ir 8 punktuose“ → Lietuvos Respublikos strateginių prekių kontrolės įstatymas 10 str. 3 d. 1 p.
Reference: „3 dalies 1, 4, 5 ir 8 punktuose“ at 10 str. 4 d. 1 p.

### 85313cff65b1
Tool says: the cited place does not exist in the same law.
Details: „3 dalies 1, 4, 5 ir 8 punktuose“ → Lietuvos Respublikos strateginių prekių kontrolės įstatymas 10 str. 3 d. 4 p.
Reference: „3 dalies 1, 4, 5 ir 8 punktuose“ at 10 str. 4 d. 1 p.

### cc5ea5884637
Tool says: the cited place does not exist in the same law.
Details: „3 dalies 1, 4, 5 ir 8 punktuose“ → Lietuvos Respublikos strateginių prekių kontrolės įstatymas 10 str. 3 d. 5 p.
Reference: „3 dalies 1, 4, 5 ir 8 punktuose“ at 10 str. 4 d. 1 p.

### a04c6836edca
Tool says: the cited place does not exist in the same law.
Details: „3 dalies 1, 4, 5 ir 8 punktuose“ → Lietuvos Respublikos strateginių prekių kontrolės įstatymas 10 str. 3 d. 8 p.
Reference: „3 dalies 1, 4, 5 ir 8 punktuose“ at 10 str. 4 d. 1 p.

---

## Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas
Citing article, whole:
31 straipsnis. Trečiosios valstybės įmonių pelno mokesčio informacijos ataskaitos reikalavimai ir jos prieinamumo visuomenei užtikrinimas
1. Trečiosios valstybės pagrindinės patronuojančiosios įmonės arba atskiros įmonės, tenkinančių šio straipsnio 2 dalyje nurodytą sąlygą, pelno mokesčio informacijos ataskaita turi atitikti šiuos kriterijus:
1) joje turi būti pateikta šio įstatymo 32 straipsnio 1 dalyje nurodyta informacija;
2) ji turi tapti prieinama visuomenei nemokamai ir elektroniniu formatu, kuris nuskaitomas mašininiu būdu, pagrindinės patronuojančiosios įmonės arba atskiros įmonės interneto svetainėje lietuvių ir (arba) anglų kalbomis (kalba) ne vėliau kaip per 12 mėnesių nuo finansinių metų, už kuriuos pelno mokesčio informacijos ataskaita yra parengta, paskutinės dienos;
3) joje turi būti nurodomas pelno mokesčio informacijos ataskaitą interneto svetainėje paskelbusios bent vienos patronuojamosios įmonės arba bent vieno filialo, kuriems taikomi valstybės narės teisės aktai, pavadinimas ir buveinė (adresas).
2. Pareiga užtikrinti šio straipsnio 1 dalyje nurodytos pelno mokesčio informacijos ataskaitos prieinamumą visuomenei yra, kai trečiosios valstybės pagrindinės patronuojančiosios įmonės metinėse konsoliduotosiose finansinėse ataskaitose nurodytos pajamos arba trečiosios valstybės atskiros įmonės metinėse finansinėse ataskaitose nurodytos pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 750 000 000 eurų.
>>> 3. Šio straipsnio [[2 dalyje]] nurodytą pareigą turi:
1) vidutinės ir didelės patronuojamosios įmonės, kurių pagrindinė patronuojančioji įmonė yra šio straipsnio 2 dalyje nurodyta įmonė;
>>> 2) šio straipsnio [[2 dalyje]] nurodytų įmonių, neturinčių vidutinės arba didelės patronuojamosios įmonės, nurodytos šios dalies 1 punkte, įsteigti filialai, kurių pardavimo grynosios pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 15 000 000 eurų;
3) šios dalies 1 punkte nenurodytos įmonės ir šios dalies 2 punkte nenurodyti filialai, jeigu tokios įmonės arba filialai veikia tik tam, kad būtų išvengta šiame skyriuje nustatytų atskaitomybės reikalavimų vykdymo.
4. Kai šio straipsnio 1 dalyje nurodytos pelno mokesčio informacijos ataskaitos trečiosios valstybės pagrindinė patronuojančioji įmonė arba atskira įmonė neparengia ar jos parengta ataskaita neatitinka šio straipsnio 1 dalyje nustatytų kriterijų, tokią ataskaitą turi parengti vidutinė arba didelė patronuojamoji įmonė arba šio straipsnio 3 dalies 2 punkte nurodytas filialas. Jeigu jie pelno mokesčio informacijos ataskaitai rengti reikalingos informacijos neturi, įmonė arba asmuo (asmenys), paskirtas (paskirti) vykdyti informacijos atskleidimo reikalavimus filiale, prašo savo pagrindinės patronuojančiosios įmonės arba atskiros įmonės pateikti informaciją, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti. Jeigu visa prašoma informacija nepateikiama, vidutinė arba didelė patronuojamoji įmonė arba filialas parengia pelno mokesčio informacijos ataskaitą, kurioje pateikiama visa turima arba gauta informacija, ir pareiškimą, kuriame nurodoma, kad jų pagrindinė patronuojančioji įmonė arba atskira įmonė nepateikė informacijos, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti, bei užtikrina jų prieinamumą visuomenei.
>>> 5. Šio straipsnio 2 ir 4 dalyse nustatytos pareigos nebetaikomos, kai 2 finansinius metus iš eilės netenkinamas šio straipsnio [[2 dalyje]] nurodytas kriterijus.

Cited place: in the same article, shown above.

OLDER EDITION (2024-12-01) of the cited article:
31 straipsnis. Trečiosios valstybės įmonių pelno mokesčio informacijos ataskaitos prieinamumo visuomenei užtikrinimas
1. Pareiga užtikrinti trečiosios valstybės pagrindinės patronuojančiosios įmonės ir atskiros įmonės pelno mokesčio ataskaitos prieinamumą visuomenei yra, kai pagrindinės patronuojančiosios įmonės metinėse konsoliduotosiose finansinėse ataskaitose nurodytos pajamos ir atskiros įmonės metinėse finansinėse ataskaitose nurodytos pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 750 000 000 eurų.
2. Šio straipsnio 1 dalyje nurodytą pareigą turi:
1) vidutinės ir didelės patronuojamosios įmonės, kurių pagrindinė patronuojančioji įmonė yra šio straipsnio 1 dalyje nurodyta įmonė;
2) šio straipsnio 1 dalyje nurodytų įmonių įsteigti filialai, kurių pardavimo grynosios pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 8 000 000 eurų;
3) šios dalies 1 punkte nenurodytos įmonės ir 2 punkte nenurodyti filialai, jeigu tokios įmonės arba filialai veikia tik tam, kad būtų išvengta šiame skyriuje nustatytų atskaitomybės reikalavimų vykdymo.
3. Kai šio straipsnio 1 dalyje nurodyta pelno mokesčio informacijos ataskaita neparengiama ir vidutinė arba didelė patronuojamoji įmonė arba filialas pelno mokesčio informacijos ataskaitai rengti reikalingos informacijos neturi, įmonė arba asmuo (asmenys), paskirtas (paskirti) vykdyti informacijos atskleidimo reikalavimus filiale, prašo savo pagrindinės patronuojančiosios įmonės arba atskiros įmonės pateikti informaciją, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti. Jeigu visa prašoma informacija nepateikiama, vidutinė arba didelė patronuojamoji įmonė arba filialas parengia pelno mokesčio informacijos ataskaitą, kurioje pateikiama visa turima arba gauta informacija, ir pareiškimą, kuriame nurodoma, kad jos pagrindinė patronuojančioji įmonė arba atskira įmonė nepateikė informacijos, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti, bei užtikrina jų prieinamumą visuomenei.
4. Šio straipsnio 3 dalies nuostatos filialui taikomos, jeigu filialą įsteigusios įmonės pagrindinė patronuojančioji įmonė, tenkinanti šio straipsnio 1 dalyje nurodytas sąlygas, neturi vidutinės arba didelės patronuojamosios įmonės, kaip nurodyta šio straipsnio 2 dalies 1 punkte.
5. Šio straipsnio 1 ir 3 dalyse nustatytos pareigos nebetaikomos, kai 2 finansinius metus iš eilės netenkinamas šio straipsnio 1 dalyje nurodytas kriterijus.
6. Šio straipsnio 2 dalyje nurodyta vidutinė ir didelė patronuojamoji įmonė arba filialas neprivalo užtikrinti pelno mokesčio informacijos ataskaitos prieinamumo visuomenei, kai trečiosios valstybės pagrindinė patronuojančioji įmonė arba atskira įmonė yra parengusi pelno mokesčio informacijos ataskaitą, kuri atitinka šiuos kriterijus:
1) ataskaita prieinama visuomenei nemokamai ir elektroniniu formatu, kuris nuskaitomas mašininiu būdu, pagrindinės patronuojančiosios įmonės arba atskiros įmonės interneto svetainėje bent viena iš Europos Sąjungos oficialiųjų kalbų ne vėliau kaip per 12 mėnesių nuo finansinių metų, už kuriuos pelno mokesčio informacijos ataskaita yra parengta, paskutinės dienos;
2) ataskaitoje nurodomas pelno mokesčio informacijos ataskaitą interneto svetainėje paskelbusios bent vienos patronuojamosios įmonės arba vieno filialo, kuriems taikomi kitos valstybės narės teisės aktai, pavadinimas ir buveinė (adresas).

OLDER EDITION (2024-12-01) of the citing provision (31 str. 3 d.):
6. Šio straipsnio 2 dalyje nurodyta vidutinė ir didelė patronuojamoji įmonė arba filialas neprivalo užtikrinti pelno mokesčio informacijos ataskaitos prieinamumo visuomenei, kai trečiosios valstybės pagrindinė patronuojančioji įmonė arba atskira įmonė yra parengusi pelno mokesčio informacijos ataskaitą, kuri atitinka šiuos kriterijus:
1) ataskaita prieinama visuomenei nemokamai ir elektroniniu formatu, kuris nuskaitomas mašininiu būdu, pagrindinės patronuojančiosios įmonės arba atskiros įmonės interneto svetainėje bent viena iš Europos Sąjungos oficialiųjų kalbų ne vėliau kaip per 12 mėnesių nuo finansinių metų, už kuriuos pelno mokesčio informacijos ataskaita yra parengta, paskutinės dienos;
2) ataskaitoje nurodomas pelno mokesčio informacijos ataskaitą interneto svetainėje paskelbusios bent vienos patronuojamosios įmonės arba vieno filialo, kuriems taikomi kitos valstybės narės teisės aktai, pavadinimas ir buveinė (adresas).

### 9478dd181fa3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  įmonių ir įmonių grupių atskaitomybės įstatymas 31 str. 2 d., bet tekstas, kuris ten buvo 2024-12-01 redakcijoje, dabar yra 31 str. 3 d.
Reference: „2 dalyje“ at 31 str. 3 d. 2 p.

### 1bc8c6cd0c73
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  įmonių ir įmonių grupių atskaitomybės įstatymas 31 str. 2 d., bet tekstas, kuris ten buvo 2024-12-01 redakcijoje, dabar yra 31 str. 3 d.
Reference: „2 dalyje“ at 31 str. 3 d.

### 57e83cadfe84
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  įmonių ir įmonių grupių atskaitomybės įstatymas 31 str. 2 d., bet tekstas, kuris ten buvo 2024-12-01 redakcijoje, dabar yra 31 str. 3 d.
Reference: „2 dalyje“ at 31 str. 5 d.

---

## Lietuvos Respublikos pakuočių ir pakuočių atliekų tvarkymo įstatymas
Citing article, whole:
3 straipsnis. Pakuočių ir pakuočių atliekų tvarkymo prioritetai
>>> ¶1 Ūkinės veiklos vykdytojai, nurodyti šio įstatymo [[2 straipsnio 20 dalies 1 punkte]], privalo vadovautis šiais pagal svarbą išdėstytais prioritetais:
1) naudoti visas galimas pakuočių atliekų prevencijos priemones pakuočių atliekų susidarymui mažinti;
2) pakartotinai naudoti pakuotes;
3) perdirbti susidariusias pakuočių atliekas ir gauti iš jų naudoti tinkamus gaminius arba antrines žaliavas, tinkamas tokiems gaminiams gaminti;
4) naudoti pakuočių atliekas energijai gauti;
5) šio įstatymo ir kitų teisės aktų nustatyta tvarka saugiai šalinti susidariusias pakuočių atliekas, kad jos nekeltų pavojaus aplinkai ir žmonių sveikatai.

Cited law (Lietuvos Respublikos pakuočių ir pakuočių atliekų tvarkymo įstatymas), 2 straipsnis today:
2 straipsnis. Pagrindinės šio Įstatymo sąvokos
1. Atliekų tvarkytojas – įmonė ar kitas juridinis asmuo, kuris tvarko atliekas pagal Atliekų tvarkymo įstatymo ir kitų teisės aktų reikalavimus.
1^1. Aerobiškai skaidi plastikinė pakuotė – plastikinė pakuotė, kurios medžiagos sudėtyje yra aerobinį skilimą į mikrodaleles spartinančių priedų.
1^2. Aerobiškai skaidus plastikinis pirkinių maišelis – plastikinis pirkinių maišelis, kurio medžiagos sudėtyje yra aerobinį skilimą į mikrodaleles spartinančių priedų.
2. Neteko galios nuo 2021-07-01
2^1. Daugkartinė pakuotė – pakuotė, kuri sumanyta, sukurta ir pateikta rinkai taip, kad per jos gyvavimo ciklą ją būtų galima ne vieną kartą panaudoti vežant prekes arba  […]
3. Neteko galios nuo 2021-07-01
4. Gamintojas (pakuočių naudotojas) – Lietuvos Respublikos teisės aktų nustatyta tvarka įregistravęs savo veiklą asmuo, gaminantis ir (ar) pakuojantis gaminius (išskyrus  […]
4^1. Gamintojų ir importuotojų organizacijų ar užstato už vienkartines pakuotes sistemos administratorių veiklos atitiktis – gamintojų ir importuotojų organizacijų ar užs […]
4^2. Gamintojų ir importuotojų organizacijų ar užstato už vienkartines pakuotes sistemos administratorių veiklos patikrinimo techninė užduotis (toliau – veiklos patikrini […]
5. Grupinė, arba antrinė, pakuotė (toliau – grupinė pakuotė) – pakuotė, kurioje vartotojams ar gaminio naudotojams pateikiama tam tikra grupė prekinių vienetų ar kuri nau […]
6. Neteko galios nuo 2025-10-07
6^1. Kombinuotoji pakuotė – iš dviejų ar daugiau skirtingų medžiagų sluoksnių, kurių negalima atskirti rankomis, pagaminta pakuotė, kurią sudaro vidinis ir išorinis medži […]
6^2. Labai lengvas plastikinis pirkinių maišelis – plastikinis pirkinių maišelis, kurio sienelės plonesnės kaip 15 mikronų ir kuris būtinas higienos tikslais arba pateiki […]
6^3. Lengvasis plastikinis pirkinių maišelis – plastikinis pirkinių maišelis, kurio sienelės plonesnės kaip 50 mikronų.
7. Neteko galios nuo 2021-07-01
7^1. Masinis renginys – kaip ši sąvoka apibrėžta Lietuvos Respublikos alkoholio kontrolės įstatyme.
8. Pakuočių atliekos – pakuotės ir pakuočių medžiagos, kurios pagal Atliekų tvarkymo įstatyme pateiktą atliekų apibrėžimą laikomos atliekomis, išskyrus pakuočių gamybos a […]
9. Neteko galios nuo 2021-07-01
10. Neteko galios nuo 2021-07-01
11. Pakuočių atliekų sutvarkymą įrodantys dokumentai – Vyriausybės ar jos įgaliotos institucijos nustatyti dokumentai, patvirtinantys susidariusių pakuočių atliekų sutvar […]
12. Pakuočių atliekų sutvarkymas – pakuočių atliekų surinkimas ir perdirbimas arba surinkimas ir naudojimas pagal Vyriausybės ar jos įgaliotos institucijos nustatytą uždu […]
13. Neteko galios nuo 2021-07-01
14. Pakuočių atliekų tvarkymo organizavimo ir finansavimo sutartis – daugiašalė sutartis tarp savivaldybės (arba savivaldybės pavedimu – komunalinių atliekų tvarkymo sist […]
15. Pakuočių gamybos atliekos – pakuočių gaminimo ar pripildymo gaminiais metu susidariusios atliekos.
16. Pakuočių gamintojas – asmuo, kuris gamina ir (ar) įveža į Lietuvos Respublikos teritoriją tuščias pakuotes, skirtas Lietuvos Respublikos vidaus rinkai.
17. Pakuočių pardavėjas – asmuo, parduodantis kitiems asmenims gamintojų ir importuotojų Lietuvos Respublikos vidaus rinkai tiekiamas pakuotes ir supakuotus (sufasuotus)  […]
18. Pakuočių platintojas – asmuo, platinantis (perduodantis kitiems asmenims) gamintojų ir importuotojų Lietuvos Respublikos vidaus rinkai tiekiamas pakuotes ir supakuotu […]
19. Pakuočių sunaudojimas savo reikmėms:
1) importuotojo į Lietuvos Respublikos teritoriją įvežtų supakuotų gaminių išpakavimas, kai šiuos gaminius išpakuoja juos į Lietuvos Respublikos teritoriją įvežęs importu […]
2) gamintojo Lietuvos Respublikos teritorijoje supakuotų gaminių išpakavimas, kai šiuos gaminius išpakuoja juos supakavęs gamintojas, planuodamas šiuos gaminius panaudoti […]
20. Pakuočių vartotojas – asmuo, naudojantis ar vartojantis supakuotus (sufasuotus) produktus.
21. Pakuotė – grąžintinas ar negrąžintinas gaminys iš bet kokių medžiagų, skirtas daiktams, pradedant žaliavomis ir baigiant perdirbtais produktais, pakuoti (fasuoti), ap […]
1) gaminys nėra pakuotė, jeigu jis yra neatskiriama kito gaminio dalis, yra skirtas tam gaminiui laikyti ir apsaugoti visą jo gyvavimo laikotarpį ir visos jo dalys naudoj […]
2) gaminys yra pakuotė, skirtas užpildyti pardavimo vietoje, taip pat vienkartiniai gaminiai, kurie parduodant užpildomi ir (ar) skirti užpildyti pardavimo vietoje, jei j […]
3) pakuotę sudarantys pakuotės komponentai ir pagalbiniai elementai yra šios pakuotės dalys. Pagalbiniai elementai, tiesiogiai prikabinti ar pritvirtinti prie gaminio ir  […]
22. Neteko galios nuo 2021-07-01
22^1. Plastikinis pirkinių maišelis – iš plastiko pagamintas maišelis (su rankenomis arba be jų), teikiamas vartotojui prekių ar produktų pardavimo vietoje.
23. Prekinė, arba pirminė, pakuotė (toliau – prekinė pakuotė) – pakuotė, kuri kartu su gaminiu sudaro prekinį vienetą ir pateikiama vartotojams ar gaminio naudotojams.
24. Neteko galios nuo 2025-10-07
25. Transporto, arba tretinė, pakuotė (toliau – transporto pakuotė) – pakuotė, kuri palengvina prekinėje ar grupinėje pakuotėje supakuotų gaminių gabenimą, tvarkymą ir ga […]
26. Ūkinės veiklos vykdytojai – teisės aktų nustatyta tvarka savo veiklą įregistravę asmenys:
1) pakuočių medžiagų tiekėjai, pakuočių gamintojai, supakuotų (sufasuotų) produktų gamintojai (pakuočių naudotojai), importuotojai, pardavėjai, platintojai, pakuočių atli […]
2) pakuočių tiekimą Lietuvos Respublikos vidaus rinkai ir pakuočių atliekų tvarkymą koordinuojančios Vyriausybės įgaliotos institucijos.
26^1. Užpildyto vienkartinio plastikinio gaminio pateikimas rinkai – užpildyto vienkartinio plastikinio gaminio, nurodyto šio įstatymo 1^1 priede, kiekvienas pirmasis tie […]
27. Užstatas – pinigų suma, pateikta už gaminio pakuotę siekiant užtikrinti, kad pakuotės ar jų atliekos bus grąžintos gamintojui ir (ar) importuotojui ir naudojamos paka […]
28. Užstato sistema – visuma organizacinių, administracinių, finansinių, informacinių ir kitų priemonių, įgyvendinamų užstato sistemos administratoriaus, siekiant, kad pa […]
29. Vienkartinė pakuotė – pakuotė, skirta naudoti pagal paskirtį vieną kartą.
29^1. Viešojo maitinimo vieta – kaip ši sąvoka apibrėžta Lietuvos Respublikos alkoholio kontrolės įstatyme.
30. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos atliekų tvarkymo įstatyme, Lietuvos Respublikos augalų apsaugos įstat […]

### c7278f65594b
Tool says: the cited place does not exist in the same law.
Details: „2 straipsnio 20 dalies 1 punkte“ → Lietuvos Respublikos pakuočių ir pakuočių atliekų tvarkymo įstatymas 2 str. 20 d. 1 p.
Reference: „2 straipsnio 20 dalies 1 punkte“ at 3 str. 1 d.

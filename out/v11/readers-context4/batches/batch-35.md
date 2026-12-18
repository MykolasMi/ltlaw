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

## Lietuvos Respublikos 2001 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Kreditorinio įsiskolinimo dengimas
>>> Suteikti teisę Mokslo ir studijų departamentui prie Švietimo ir mokslo ministerijos šiuo įstatymu patvirtintus 700 tūkst. litų panaudoti mokslo ir studijų įstaigų kreditoriniam įsiskolinimui dengti.
Įstatymas papildytas straipsniu:
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
1 priedėlis
LIETUVOS RESPUBLIKOS 2001 METŲ
VALSTYBĖS BIUDŽETAS
tūkst. Lt
Pajamos
Iš viso
Juridinių asmenų pelno mokestis
315000
Pridėtinės vertės mokestis
3698478
Akcizai
1284159
Loterijų ir azartinių lošimų mokestis
25000
Mokestis už valstybinius gamtos išteklius
42105
Tarptautinės prekybos ir sandorių mokesčiai
131600
Mokestis už aplinkos teršimą
4388
NEMOKESTINĖS PAJAMOS
Lietuvos banko likutinis pelnas
98000
Pajamos iš patalpų nuomos
11000
Palūkanos už kapitalo naudojimą
7140
Dividendai
30298
Palūkanos už paskolas
227006
Palūkanos už depozitus
8100
Rinkliavos
87850
Konsulinis mokestis
11000
Biudžetinių įstaigų pajamos, gautos už teikiamas paslaugas
207817
Asignavimų valdytojų administruojamos pajamos
269740
Pajamos iš baudų ir konfiskacijos
34345
Kitos nemokestinės pajamos
14830
PAJAMOS IŠ KAPITALO
Ilgalaikio turto realizavimo pajamos
600
IŠ VISO
6508456
ASIGNAVIMAI
tūkst. Lt
Ministerijų, departamentų,
Valstybinių tarnybų, įstaigų ir organizacijų – asignavimų valdytojų
pavadinimas
Iš viso
Iš jų:
paprastosioms išlaidoms
nepapras-tosioms
išlaidoms
iš viso
iš jų darbo užmokes-čiui
Lietuvos Respublikos Prezidentūra
13277
12477
3606
800
Lietuvos Respublikos Seimo kanceliarija
55115
52595
24711
2520
Vyriausioji rinkimų komisija
531
531
351
Seimo kontrolierių įstaiga
2305
2265
1560
40
Lietuvos Respublikos Konstitucinis Teismas
4215
4215
2633
Lietuvos Respublikos valstybės kontrolė
14758
14558
10006
200
Valstybinė lietuvių kalbos komisija prie Lietuvos Respublikos Seimo
3253
3253
1864
Vyriausioji tarnybinės etikos komisija
689
689
300
Žurnalistų etikos inspektoriaus tarnyba
227
200
112
27
Nacionalinė sveikatos taryba
136
136
86
Vaiko teisių apsaugos kontrolieriaus įstaiga
593
543
234
50
Moterų ir vyrų lygių galimybių kontrolieriaus tarnyba
394
394
240
Valstybinė paminklosaugos komisija
587
587
418
Lietuvos Respublikos vertybinių popierių komisija
2765
2765
1526
Lietuvos Respublikos Vyriausybės kanceliarija
14534
13494
6954
1040
Valstybinė kainų ir energetikos kontrolės komisija
2080
2080
1392
I. Ministerijos
Aplinkos ministerija
36244
31939
15171
4305
Finansų ministerija
1508654
1411735
8488
96919
Iš jų: Vyriausybės rezervui
10205
10205
Krašto apsaugos ministerija
585132
511060
204238
74072
Kultūros ministerija
83740
76726
16438
7014
Iš jų: Valdovų rūmams atstatyti
1000
1000
Socialinės apsaugos ir darbo ministerija
486973
479102
7395
7871
Susisiekimo ministerija
32826
26153
3775
6673
Sveikatos apsaugos ministerija
140297
75247
36778
65050
Švietimo ir mokslo ministerija
417479
386658
198590
30821
Teisingumo ministerija
31728
26348
13540
5380
Ūkio ministerija
145372
94412
5150
50960
Užsienio reikalų ministerija
142707
107821
43236
34886
Vidaus reikalų ministerija
167201
144708
42153
22493
Žemės ūkio ministerija
474387
467908
8608
6479
Iš jų: Valstybės įmonės Lietuvos žemės ūkio ir maisto produktų rinkos reguliavimo agentūros nuostoliams padengti
20000
20000
II. Apskritys
Alytaus apskrities viršininko
Administracija
20648
19107
9611
1541
Iš jų: žemės reformai vykdyti
2271
2271
Kauno apskrities viršininko administracija
58331
52021
25949
6310
Iš jų: žemės reformai vykdyti
4203
4203
Klaipėdos apskrities viršininko administracija
42613
35123
16407
7490
Iš jų: žemės reformai vykdyti
3448
3448
Marijampolės apskrities viršininko administracija
25282
21009
8561
4273
Iš jų: žemės reformai vykdyti
2151
2151
Panevėžio apskrities viršininko administracija
37488
29385
13215
8103
Iš jų: žemės reformai vykdyti
4401
4401
Šiaulių apskrities viršininko administracija
46030
39510
17956
6520
Iš jų: žemės reformai vykdyti
4421
4421
Tauragės apskrities viršininko administracija
14660
11730
5671
2930
Iš jų: žemės reformai vykdyti
1741
1741
Telšių apskrities viršininko administracija
21752
19222
9026
2530
Iš jų: žemės reformai vykdyti
1831
1831
Utenos apskrities viršininko administracija
31854
28934
12093
2920
Iš jų: žemės reformai vykdyti
4201
4201
Vilniaus apskrities viršininko administracija
65226
59246
29302
5980
Iš jų: žemės reformai vykdyti
5124
5124
III. Departamentai, tarnybos ir inspekcijos
Lietuvos archyvų departamentas prie Lietuvos Respublikos Vyriausybės
9077
8777
6018
300
Europos teisės departamentas prie Lietuvos Respublikos Vyriausybės
1176
1126
728
50
Europos komitetas prie Lietuvos Respublikos Vyriausybės
5937
5937
2270
Kūno kultūros ir sporto departamentas prie Lietuvos Respublikos Vyriausybės
29810
29222
2700
588
Tautinių mažumų ir išeivijos departamentas prie Lietuvos Respublikos Vyriausybės
5895
4735
2104
1160
Statistikos departamentas prie Lietuvos Respublikos Vyriausybės
49779
48779
29784
1000
Mokestinių ginčų komisija prie Lietuvos Respublikos Vyriausybės
1272
1272
835
Vyriausioji administracinių ginčų komisija
961
961
605
Informacinės visuomenės plėtros komitetas prie Lietuvos Respublikos Vyriausybės
4196
3016
718
1180
Valstybinė lošimų priežiūros komisija prie Lietuvos Respublikos Vyriausybės
700
700
308
Lietuvos Respublikos konkurencijos taryba
2409
2259
1514
150
Valstybinė tabako ir alkoholio kontrolės tarnyba prie Lietuvos Respublikos Vyriausybės
1194
1194
690
Viešųjų pirkimų tarnyba prie Lietuvos Respublikos Vyriausybės
1195
1045
671
150
Ginklų fondas prie Lietuvos Respublikos Vyriausybės
19597
7809
456
11788
Lietuvos ekonominės plėtros agentūra
2266
2266
1440
Lietuvos Respublikos valstybės saugumo departamentas
32990
27925
17933
5065
Mokslo ir studijų departamentas prie Švietimo ir mokslo ministerijos
5052
4852
761
200
Valstybinė maisto ir veterinarijos tarnyba
21338
17789
11195
3549
Valstybinė atominės energetikos saugos inspekcija
3301
3301
1193
Lietuvos Respublikos specialiųjų tyrimų tarnyba
13746
13746
9204
Vyriausybinių ryšių centras prie Lietuvos Respublikos valstybės saugumo departamento
3668
3668
2043
IV. Įmonės ir organizacijos
Aplinkos ministerijos valdymo sritis
Miškų ir saugomų teritorijų departamentas prie Aplinkos ministerijos
29077
27521
8825
1556
Lietuvos hidrometeorologijos tarnyba prie Aplinkos ministerijos
4599
4599
3217
Lietuvos geologijos tarnyba prie
Aplinkos ministerijos
4479
4479
2090
Valstybinė teritorijų planavimo ir
Statybos inspekcija prie Aplinkos
ministerijos
559
559
398
Žemės ir kito nekilnojamojo turto
Kadastro ir registro valstybės įmonė
150
150
Lietuvos standartizacijos departamentas
3208
3100
1460
108
Valstybinė metrologijos tarnyba
2451
1641
440
810
Nacionalinis akreditacijos biuras
817
757
406
60
Finansų ministerijos valdymo sritis
Muitinės departamentas prie Finansų
ministerijos
99423
88001
58117
11422
Finansų ministerijos mokymo centras
1318
1188
670
130
Revizijų departamentas prie Finansų ministerijos
7501
7501
5365
Valstybinė mokesčių inspekcija prie Finansų ministerijos
137557
126483
67555
11074
Valstybės dokumentų technologinės
Apsaugos tarnyba prie Finansų
ministerijos
2265
2265
1538
Kultūros ministerijos valdymo sritis
Kultūros ministerijos Kultūros vertybių apsaugos departamentas
16523
16523
2238
Nacionalinė Martyno Mažvydo biblioteka
10603
9403
5814
1200
Lietuvos aklųjų biblioteka
1010
1010
656
Lietuvos nacionalinis muziejus
3248
3248
2199
Lietuvos dailės muziejus
5300
5300
3512
Valstybinis M.K.Čiurlionio dailės muziejus
2974
2974
1799
Lietuvos nacionalinis operos ir baleto teatras
10586
10586
Lietuvos nacionalinis dramos teatras
2838
2838
Lietuvos nacionalinė filharmonija
10620
10620
Socialinės apsaugos ir darbo ministerijos valdymo sritis
Vaikų teisių apsaugos tarnyba prie Socialinės apsaugos ir darbo ministerijos
52
52
35
Valstybinė darbo inspekcija prie Socialinės apsaugos ir darbo ministerijos
6402
6302
4017
100
Susisiekimo ministerijos valdymo sritis
Lietuvos valstybinė tiltų inspekcija
37
37
24
Valstybinė kelių transporto inspekcija
13481
13381
3156
100
Valstybinė vidaus vandenų laivybos inspekcija
734
734
500
Valstybinė geležinkelio inspekcija
293
293
188
Transporto investicijų direkcija
274
274
209
Civilinės aviacijos administracija
3921
3361
1600
560
Ryšių reguliavimo tarnyba
8888
6188
4100
2700
Sveikatos apsaugos ministerijos valdymo sritis
Valstybinė ligonių kasa
411076
411076
Teisingumo ministerijos valdymo sritis
Teismų departamentas prie Teisingumo ministerijos
554
554
368
Kalėjimų departamentas prie Teisingumo ministerijos
90464
90464
49542
Valstybinis patentų biuras
1918
1588
867
330
Lietuvos metrologijos inspekcija
1790
1618
1084
172
Valstybinė duomenų apsaugos inspekcija
660
600
332
60
Nacionalinė vartotojų teisių apsaugos taryba
490
450
367
40
Ūkio ministerijos valdymo sritis
Valstybinis turizmo departamentas prie Ūkio ministerijos
1608
1608
320
Valstybinė ne maisto produktų inspekcija prie Ūkio ministerijos
3871
3871
2832
Energetikos valstybinė inspekcija prie Ūkio ministerijos
2798
2798
2031
Įmonių bankroto valdymo departamentas prie Ūkio ministerijos
850
840
550
10
Vidaus reikalų ministerijos valdymo sritis
Lietuvos Respublikos Prezidento, Seimo Pirmininko, Ministro Pirmininko ir oficialių svečių apsaugos departamentas prie VRM
15690
15690
11412
Priešgaisrinės apsaugos ir gelbėjimo departamentas prie Vidaus reikalų ministerijos
84667
82337
58646
2330
Valstybės sienos apsaugos tarnyba prie Vidaus reikalų ministerijos
123191
104233
68964
18958
Mokesčių policijos departamentas prie Vidaus reikalų ministerijos
8996
8996
6693
Policijos departamentas prie Vidaus reikalų ministerijos
389393
384287
269407
5106
Viešoji įstaiga Valstybės ir savivaldybių tarnautojų mokymo centras „Dainava“
190
190
Lietuvos viešojo administravimo institutas
1000
1000
Žemės ūkio ministerijos valdymo sritis
Žemės ir maisto ūkio integracijos į Europos Sąjungą departamentas prie Žemės ūkio ministerijos
1154
1154
793
Valstybinė sėklų ir grūdų tarnyba prie Žemės ūkio ministerijos
2688
2688
1859
Valstybinė gyvulių veislininkystės priežiūros tarnyba prie Žemės ūkio ministerijos
1319
1319
914
Žuvininkystės departamentas prie Žemės ūkio ministerijos
853
853
470
Nacionalinė žemės tarnyba prie Žemės ūkio ministerijos
48883
28883
5437
20000
Lietuvos Respublikos žemės ūkio rūmai
1961
1961
Nacionalinė mokėjimo agentūra prie Žemės ūkio ministerijos
2364
2364
1314
V. Teisėsaugos institucijos
Lietuvos Aukščiausiasis Teismas
8990
8990
6480
Generalinė prokuratūra
64852
64852
44633
Teismai
97079
97079
67538
VI. Švietimo, kultūros ir kitos įstaigos bei organizacijos
Teismo medicinos institutas
5407
5407
3991
Viešoji įstaiga Technikos priežiūros tarnyba
680
680
490
Lietuvos technikos biblioteka
2836
2836
1525
Lietuvos medicinos biblioteka
784
784
560
Viešoji įstaiga Spaudos, radijo ir televizijos rėmimo fondas
2000
2000
Valstybinė jaunimo reikalų taryba
1586
1586
177
Lietuvos smulkaus ir vidutinio verslo plėtros agentūra
2170
2170
1100
Viešoji įstaiga Nacionalinė regionų plėtros agentūra
201
201
Lietuvos prekybos, pramonės ir amatų rūmų asociacija
202
202
Komisija privalomam registruoti turtui įvertinti
181
181
134
Etninės kultūros globos taryba
339
339
241
Lietuvos gyventojų genocido ir rezistencijos tyrimo centras
3198
3198
2118
Lietuvos gyventojų genocido ir rezistencijos tyrimo, aukų rėmimo ir atminimo įamžinimo fondas
467
467
45
Lietuvos nacionalinis radijas ir televizija
43055
42254
801
Lietuvos šaulių sąjunga
1598
1598
548
Valstybės įmonė Poilsio namai „Baltija“
1187
1187
267
Lietuvos tūkstantmečio minėjimo direkcija prie Lietuvos Respublikos Prezidento kanceliarijos
555
555
156
Mokslininkų rūmai
172
172
121
Lietuvių grįžimo į Tėvynę informacijos centras
126
126
79
Lietuvos samariečių bendrija
236
236
Mokslas ir studijos
611927
572663
322099
39264
Iš jų: Kunigų seminarijoms
1307
1307
Viešoji įstaiga Lietuvos Respublikos audito, apskaitos ir turto vertinimo institutas
300
300
Lietuvos invalidų reikalų taryba prie Lietuvos Respublikos Vyriausybės
20369
20369
145
Tarptautinės komisijos nacių ir sovietinio okupacinių režimų nusikaltimams Lietuvoje įvertinti sekretoriatas
446
446
147
Viešoji įstaiga Vertimo, dokumentacijos ir informacijos centras
1222
1182
878
40
Lietuvos Raudonojo Kryžiaus draugija
374
374
Tradicinių religinių bendrijų maldos namams atstatyti ir kitoms reikmėms
3123
3123
Iš jų: Kauno Kristaus Prisikėlimo parapijai
500
500
Specialusis fondas veikiančioms ir besisteigiančioms profesinėms sąjungoms remti
100
100
Viešoji įstaiga Nusikalstamumo prevencijos Lietuvoje centras
307
307
Viešoji įstaiga Centrinė finansų ir kontraktų agentūra
441
441
Dotacija politinėms partijoms ir politinėms organizacijoms
524
524
Valstybės įmonė Vilniaus mazuto saugykla
164
164
IŠ VISO:
7414456
6806184
2018316
608308
Išlaidos viršija pajamas
906000
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
2 priedėlis
(Lietuvos Respublikos
2001 m. gruodžio 11 d.
įstatymo Nr. IX-641
redakcija)
LIETUVOS RESPUBLIKOS 2001 METŲ
VALSTYBĖS BIUDŽETO ASIGNAVIMAI
tūkst. Lt
Pavadinimas
Iš viso
Iš jų:
paprastosioms išlaidoms
Nepaprasto-sioms išlaidoms
iš viso
iš jų darbo užmokes-čiui
Bendrosios valstybės paslaugos
687161
617424
355580
69737
iš jų:
valstybės valdymo išlaidos
190037
175371
102458
14666
fundamentalūs moksliniai tyrimai
160625
152125
80922
8500
Krašto apsauga
717505
626520
279782
90985
iš jų:
Krašto apsaugos ministerija
569838
498056
202181
71782
Viešoji tvarka ir visuomenės apsauga
949261
893224
596051
56037
Švietimas
1017748
956755
489932
60993
Sveikatos priežiūra
589256
521223
44280
68033
Socialinė apsauga, globa ir rūpyba
633556
623349
56859
10207
Sveikatingumas (sportas), rekreacija, kultūra
235901
225138
38670
10763
Kuro ir energijos tiekimo paslaugos
6099
6099
3224
Žemės ūkis, miškininkystė, žuvininkystė ir veterinarija
687572
615488
59467
72084
Mineralinių išteklių gavyba (išskyrus kurą), pramonė ir statyba
151722
100454
8188
51268
Transportas ir ryšiai
66757
53724
14383
13033
Kita ekonominė veikla
70769
64972
34239
5797
iš jų:
Aplinkos ministerija ir jos valdymo sritis
43460
38603
18604
4857
Išlaidos, nepriskirtinos pagrindinių funkcijų grupėms
1601149
1501778
37661
99371
iš jų:
valstybės skolos aptarnavimo išlaidos
1014827
919808
95019
dotacijos ir kompensacija savivaldybėms
251048
251048
IŠ VISO:
7414456
6806148
2018316
608308
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
3 priedėlis
LIETUVOS RESPUBLIKOS 2001 METŲ VALSTYBĖS INSTITUCIJŲ, ĮSTAIGŲ, VYKDANČIŲ VIEŠOJO ADMINISTRAVIMO FUNKCIJAS, IR KONTROLĖS INSTITUCIJŲ PAJAMŲ UŽ TEIKIAMAS PASLAUGAS ĮMOKOS Į […]
tūkst. Lt
Institucijos, įstaigos pavadinimas
Aplinkos ministerija
918
Susisiekimo ministerija
47
Sveikatos apsaugos ministerija (Farmacijos departamentas prie Sveikatos apsaugos ministerijos)
2100
Ūkio ministerija
500
Užsienio reikalų ministerija
10
Žemės ūkio ministerija
720
Statistikos departamentas prie Lietuvos Respublikos Vyriausybės
6500
Valstybinė maisto ir veterinarijos tarnyba
600
Valstybinė ne maisto produktų inspekcija
149
Miškų ir saugomų teritorijų departamentas prie Aplinkos ministerijos
5028
Lietuvos geologijos tarnyba prie Aplinkos ministerijos
100
Muitinės departamentas prie Finansų ministerijos
6198
Valstybinė mokesčių inspekcija prie Finansų ministerijos
34924
Valstybinė darbo inspekcija prie Socialinės apsaugos ir darbo ministerijos
51
Civilinės aviacijos administracija
2110
Valstybinė vidaus vandenų laivybos inspekcija
450
Įmonių bankroto valdymo departamentas prie Ūkio ministerijos
40
Energetikos valstybinė inspekcija prie Ūkio ministerijos
560
Valstybinė metrologijos tarnyba
240
Lietuvos standartizacijos departamentas
580
Nacionalinis akreditacijos biuras
160
Nacionalinė žemės tarnyba prie Žemės ūkio ministerijos
170
Valstybinė sėklų ir grūdų tarnyba prie Žemės ūkio ministerijos
130
Hidrometeorologijos tarnyba
250
Ryšių reguliavimo tarnyba
11888*
Iš viso:
74423
* Iš šių lėšų 3000 tūkst. Lt skirti bendroms biudžeto reikmėms.
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
4 priedėlis
LIETUVOS RESPUBLIKOS 2001 METŲ
tūkst. Lt
Asignavimų valdytojai
Iš viso
4500
104000
96240
9000
16000^*
40000
Iš viso:
269740
* Iš šių lėšų 4000 tūkst. Lt skirti bendroms biudžeto reikmėms.
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
5 priedėlis
ASIGNAVIMŲ TEISMAMS PASKIRSTYMAS
tūkst. Lt
Asignavimų valdytojų pavadinimas
Iš viso
Iš jų:
paprastosioms išlaidoms
nepapras-tosioms išlaidoms
iš viso
iš jų darbo užmokesčiui
Lietuvos apeliacinis teismas
4436
4436
3226
Vilniaus apygardos teismas
7784
7784
5698
Kauno apygardos teismas
5639
5639
4201
Klaipėdos apygardos teismas
3294
3294
2436
Šiaulių apygardos teismas
3244
3244
2288
Panevėžio apygardos teismas
3296
3296
2436
Vilniaus miesto 1-os apylinkės teismas
4702
4702
3308
Vilniaus miesto 2-os apylinkės teismas
2862
2862
2032
Vilniaus miesto 3-os apylinkės teismas
2290
2290
1424
Vilniaus miesto 4-os apylinkės teismas
770
770
496
Kauno miesto apylinkės teismas
5678
5678
3991
Klaipėdos miesto apylinkės teismas
3576
3576
2577
Šiaulių miesto apylinkės teismas
2255
2255
1583
Panevėžio miesto apylinkės teismas
2681
2681
1908
Druskininkų miesto apylinkės teismas
556
556
371
Palangos miesto apylinkės teismas
537
537
356
Akmenės rajono apylinkės teismas
694
694
451
Alytaus rajono apylinkės teismas
1809
1809
1257
Anykščių rajono apylinkės teismas
653
653
402
Biržų rajono apylinkės teismas
661
661
406
Ignalinos rajono apylinkės teismas
545
545
360
Jonavos rajono apylinkės teismas
876
876
596
Joniškio rajono apylinkės teismas
578
578
390
Jurbarko rajono apylinkės teismas
699
699
480
Kaišiadorių rajono apylinkės teismas
871
871
573
Kauno rajono apylinkės teismas
1086
1086
750
Kėdainių rajono apylinkės teismas
1027
1027
714
Kelmės rajono apylinkės teismas
617
617
417
Klaipėdos rajono apylinkės teismas
849
849
497
Kretingos rajono apylinkės teismas
716
716
490
Kupiškio rajono apylinkės teismas
545
545
365
Lazdijų rajono apylinkės teismas
892
892
565
Marijampolės rajono apylinkės teismas
1590
1590
1127
Mažeikių rajono apylinkės teismas
927
927
595
Molėtų rajono apylinkės teismas
632
632
428
Pakruojo rajono apylinkės teismas
536
536
336
Pasvalio rajono apylinkės teismas
519
519
343
Plungės rajono apylinkės teismas
712
712
480
Prienų rajono apylinkės teismas
577
577
390
Radviliškio rajono apylinkės teismas
835
835
577
Raseinių rajono apylinkės teismas
680
680
471
Rokiškio rajono apylinkės teismas
725
725
470
Skuodo rajono apylinkės teismas
496
496
330
Šakių rajono apylinkės teismas
651
651
445
Šalčininkų rajono apylinkės teismas
766
766
500
Šiaulių rajono apylinkės teismas
936
936
638
Šilalės rajono apylinkės teismas
586
586
392
Šilutės rajono apylinkės teismas
1070
1070
725
Širvintų rajono apylinkės teismas
482
482
340
Švenčionių rajono apylinkės teismas
540
540
340
Tauragės rajono apylinkės teismas
893
893
604
Telšių rajono apylinkės teismas
777
777
522
Trakų rajono apylinkės teismas
956
956
670
Ukmergės rajono apylinkės teismas
863
863
589
Utenos rajono apylinkės teismas
866
866
606
Varėnos rajono apylinkės teismas
614
614
400
Vilkaviškio rajono apylinkės teismas
796
796
530
Vilniaus rajono apylinkės teismas
1270
1270
843
Visagino miesto apylinkės teismas
607
607
400
Zarasų rajono apylinkės teismas
565
565
355
Lietuvos vyriausiasis administracinis teismas
2280
2280
1619
Vilniaus apygardos administracinis teismas
2420
2420
1604
Kauno apygardos administracinis teismas
1528
1528
992
Klaipėdos apygardos administracinis teismas
964
964
690
Šiaulių apygardos administracinis teismas
878
878
570
Panevėžio apygardos administracinis teismas
824
824
573
Iš viso:
97079
97079
67538
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
6 priedėlis
SAVIVALDYBIŲ BIUDŽETAMS PROGNOZUOJAMOS MOKESTINĖS PAJAMOS IR FIZINIŲ ASMENŲ PAJAMŲ MOKESČIO DALYS
tūkst. Lt
Savivaldybės pavadinimas
Fizinių asmenų pajamų mokesčio dalis (proc.)
Prognozuojamos mokestinės pajamos
mokestinės pajamos savivaldybės teritorijoje
pajamos iš Valstybės iždo mokestinėms pajamoms išlyginti
pajamos iš Valstybės iždo išlaidų struktūros skirtumams išlyginti
Vilniaus miesto
30,69
346870
0
100401
Alytaus miesto
67,22
44366
0
16545
Birštono
100
2353
524
1615
Druskininkų
100
12834
1774
7158
Kauno miesto
55,67
236229
0
67300
Klaipėdos miesto
46,01
116834
0
37578
Marijampolės
98,61
42003
0
18209
Neringos
8,49
1642
0
905
Palangos miesto
34,21
11294
0
5457
Panevėžio miesto
62,33
76595
0
26821
Šiaulių miesto
74,58
83525
0
30102
Visagino miesto
100
12004
3466
7159
Akmenės rajono
100
16987
1681
10809
Alytaus rajono
100
9928
4534
9744
Anykščių rajono
100
15755
2752
12967
Biržų rajono
100
20509
485
12873
Ignalinos rajono
31,04
14778
0
10147
Jonavos rajono
92,78
31554
0
14463
Joniškio rajono
100
14661
2392
11183
Jurbarko rajono
100
13517
4724
13105
Kaišiadorių rajono
85,02
21429
0
10840
Kauno rajono
100
29468
9562
18873
Kėdainių rajono
100
34800
2693
19847
Kelmės rajono
100
12168
6080
15109
Klaipėdos rajono
96,15
25974
0
13662
Kretingos rajono
100
18244
4314
12828
Kupiškio rajono
100
9906
2418
9090
Lazdijų rajono
100
10208
2975
9883
Mažeikių rajono
42,76
38896
0
20326
Molėtų rajono
100
12070
1362
9738
Pakruojo rajono
100
12981
2211
10702
Panevėžio rajono
100
17225
3151
15162
Pasvalio rajono
100
14732
2952
11642
Plungės rajono
100
20019
3028
13670
Prienų rajono
100
15077
2864
9871
Radviliškio rajono
100
23282
3693
17048
Raseinių rajono
100
15683
5313
14857
Rokiškio rajono
100
22099
1732
15250
Skuodo rajono
100
7540
4056
9450
Šakių rajono
100
13910
4583
13415
Šalčininkų rajono
100
14310
4043
12982
Šiaulių rajono
100
18614
5690
16496
Šilalės rajono
100
9822
4587
12178
Šilutės rajono
100
25356
3706
18556
Širvintų rajono
100
7875
2186
7053
Švenčionių rajono
100
17243
1382
12682
Tauragės rajono
100
23292
4227
15416
Telšių rajono
100
26781
4013
16822
Trakų rajono
100
20333
659
10978
Ukmergės rajono
100
23021
2916
15075
Utenos rajono
72,54
30414
0
15408
Varėnos rajono
100
15128
1959
12781
Vilkaviškio rajono
100
17375
6225
14399
Vilniaus rajono
100
28522
11113
21160
Zarasų rajono
100
9779
2055
9602
Elektrėnų
100
14174
1869
7209
Kalvarijos
100
3548
2479
4500
Kazlų Rūdos
100
6235
1361
4337
Pagėgių
100
2949
2070
4475
Rietavo
100
3121
1700
3938
Iš viso:
1817841
149559
921851
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
7 priedėlis
VALSTYBĖS BIUDŽETO BENDROJI DOTACIJA MOKESTINĖMS PAJAMOMS IŠLYGINTI IR BENDROSIOS DOTACIJOS KOMPENSACIJOS SAVIVALDYBĖMS
tūkst. Lt
Savivaldybės pavadinimas
Bendroji dotacija mokestinėms
pajamoms išlyginti
Bendrosios dotacijos kompensacijų suma
priimtiems sprendimams vykdyti
pajamų mažėjimui dengti
Vilniaus miesto
0
360
0
Alytaus miesto
0
60
4743
Birštono
314
6
7921
Druskininkų
1061
25
5519
Kauno miesto
0
241
0
Klaipėdos miesto
0
135
0
Marijampolės
0
65
5598
Neringos
0
3
10316
Palangos miesto
0
19
3516
Panevėžio miesto
0
96
0
Šiaulių miesto
0
107
4075
Visagino miesto
2073
25
9711
Akmenės rajono
1005
39
830
Alytaus rajono
2711
35
3676
Anykščių rajono
1645
47
422
Biržų rajono
290
46
329
Ignalinos rajono
0
36
2705
Jonavos rajono
0
52
23
Joniškio rajono
1430
40
3449
Jurbarko rajono
2824
47
1909
Kaišiadorių rajono
0
39
1151
Kauno rajono
5717
68
2344
Kėdainių rajono
1610
71
0
Kelmės rajono
3635
54
1697
Klaipėdos rajono
0
49
2820
Kretingos rajono
2580
46
1883
Kupiškio rajono
1445
33
4493
Lazdijų rajono
1779
36
2135
Mažeikių rajono
0
71
3260
Molėtų rajono
815
35
1767
Pakruojo rajono
1322
38
4429
Panevėžio rajono
1884
55
731
Pasvalio rajono
1765
42
3176
Plungės rajono
1811
49
797
Prienų rajono
1713
35
2640
Radviliškio rajono
2208
61
1773
Raseinių rajono
3177
53
1892
Rokiškio rajono
1035
55
1192
Skuodo rajono
2425
34
6255
Šakių rajono
2741
48
2125
Šalčininkų rajono
2417
47
1332
Šiaulių rajono
3402
59
2115
Šilalės rajono
2743
44
6379
Šilutės rajono
2214
65
0
Širvintų rajono
1307
25
3974
Švenčionių rajono
827
46
877
Tauragės rajono
2528
55
2305
Telšių rajono
2399
60
963
Trakų rajono
393
39
0
Ukmergės rajono
1743
54
1485
Utenos rajono
0
55
0
Varėnos rajono
1172
46
0
Vilkaviškio rajono
3722
52
3132
Vilniaus rajono
6645
76
2556
Zarasų rajono
1229
34
2403
Elektrėnų
1118
25
2359
Kalvarijos
1483
16
1354
Kazlų Rūdos
814
16
0
Pagėgių
1238
16
693
Rietavo
1017
14
566
Iš viso:
89426
3300
143795
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
8 priedėlis
(Lietuvos Respublikos
2001 m. gruodžio 11 d.
įstatymo Nr. IX-641
redakcija)
Savivaldybės pavadinimas
Karo prievolei administruoti
Valstybinių pašalpų šeimoms, auginančioms vaikus, įstatymo pakeitimo ir papildymo įstatymui vykdyti
Vilniaus miesto
61
206,1
Alytaus miesto
46
7,9
Birštono
23
Druskininkų
46
10,5
Kauno miesto
54
47,3
Klaipėdos miesto
46
90,6
Marijampolės
46
7,9
Neringos
23
Palangos miesto
46
5,3
Panevėžio miesto
46
13,1
Šiaulių miesto
46
10,5
Visagino miesto
46
32,8
Akmenės rajono
46
2,6
Alytaus rajono
46
1,3
Anykščių rajono
46
Biržų rajono
46
4
Ignalinos rajono
46
6,6
Jonavos rajono
46
14,4
Joniškio rajono
46
6,6
Jurbarko rajono
46
2,6
Kaišiadorių rajono
46
2,6
Kauno rajono
46
7,9
Kėdainių rajono
46
13,1
Kelmės rajono
46
4
Klaipėdos rajono
46
11,8
Kretingos rajono
46
4
Kupiškio rajono
46
5,3
Lazdijų rajono
46
2,6
Mažeikių rajono
46
11,8
Molėtų rajono
46
1,3
Pakruojo rajono
46
2,6
Panevėžio rajono
46
Pasvalio rajono
46
Plungės rajono
46
5,3
Prienų rajono
46
Radviliškio rajono
46
1,3
Raseinių rajono
46
Rokiškio rajono
46
2,6
Skuodo rajono
46
1,3
Šakių rajono
46
Šalčininkų rajono
46
19,7
Šiaulių rajono
46
6,6
Šilalės rajono
46
Šilutės rajono
46
7,9
Širvintų rajono
46
1,3
Švenčionių rajono
46
2,6
Tauragės rajono
46
1,3
Telšių rajono
46
5,3
Trakų rajono
46
10,5
Ukmergės rajono
46
2,6
Utenos rajono
46
2,6
Varėnos rajono
46
1,3
Vilkaviškio rajono
46
5,3
Vilniaus rajono
46
23,6
Zarasų rajono
46
Elektrėnų
46
7,9
Kalvarijos
46
1,3
Kazlų Rūdos
46
1,3
Pagėgių
46
Rietavo
23
1,3
Iš viso:
2714
650
Vilniaus miesto savivaldybės biudžetui Senamiesčio atgaivinimo programai vykdyti – 3000 tūkst. litų, Vaikų su negalia užimtumo programai vykdyti – 700 tūkst. litų, Narkot […]
Kauno miesto savivaldybės biudžetui P. Mažylio gimdymo namams rekonstruoti – 598 tūkst. litų;
Klaipėdos miesto savivaldybės biudžetui Narkotikų kontrolės ir narkomanijos prevencijos programai vykdyti – 400 tūkst. litų;
Neringos savivaldybės biudžetui Nidos oro uostui rekonstruoti – 674 tūkst. litų;
Palangos miesto savivaldybės biudžetui Rąžės upės daliai ekologiškai sutvarkyti – 709 tūkst. litų;
Kauno rajono savivaldybės biudžetui Lapių pagrindinės mokyklos statybai – 500 tūkst. litų;
Kėdainių rajono savivaldybės biudžetui J. Paukštelio gimnazijai rekonstruoti – 800 tūkst. litų;
Pasvalio rajono savivaldybei Pasvalio miesto poliklinikos statybai – 800 tūkst. litų;
Rokiškio rajono savivaldybei Pandėlio vidurinės mokyklos specialiosioms internatinėms klasėms finansuoti – 400 tūkst. litų;
Kalvarijos savivaldybės biudžetui – 1011 tūkst. litų, Kazlų Rūdos savivaldybės biudžetui – 470 tūkst. litų, Pagėgių savivaldybės biudžetui – 695 tūkst. litų ir Rietavo sa […]
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
9 priedėlis
2001 METŲ PRIVATIZAVIMO FONDO LĖŠŲ SĄMATA
680948
Iš jų:
1) rezervuotos lėšos gyventojų santaupoms atkurti ir su tuo susijusioms išlaidoms padengti, taip pat Lietuvos Respublikos Vyriausybės sprendimu rezerviniam (stabilizavimo […]
680000
2) išduota paskola
948
II. Numatoma Privatizavimo fondo pajamų 2001 metais
1194450
Iš jų:
rezervuojama gyventojų santaupoms atkurti ir su tuo susijusioms išlaidoms padengti, taip pat Lietuvos Respublikos Vyriausybės sprendimu rezerviniam (stabilizavimo) fondui […]
886300
III. Išlaidos
1. Gyventojų santaupoms atkurti ir su tuo susijusioms išlaidoms padengti, taip pat Lietuvos Respublikos Vyriausybės sprendimu rezerviniam (stabilizavimo) fondui sudaryti
1566300
Iš jų:
1) gyventojų santaupoms atkurti ir su tuo susijusioms išlaidoms padengti
25000
2) rezerviniam (stabilizavimo) fondui sudaryti
1541300
2. Smulkaus ir vidutinio verslo skatinimo fondui sudaryti bei Vyriausybės patvirtintoms šalies programoms įgyvendinti
278150*
iš jų:
Garantinio fondo dalinio finansavimo iš Privatizavimo fondo lėšų programai
23000
3. Privatizavimo komisijos ir Turto fondo funkcijoms atlikti ir ekspertų paslaugoms apmokėti
20000
4. Objektams parengti privatizavimui
10000
5. Iš viso išlaidų
1874450
948
* Iš jų 122150 tūkst. litų naudojama pagal atskirą Lietuvos Respublikos Vyriausybės sprendimą.
Lietuvos Respublikos
2000 m. gruodžio 19 d.
įstatymo Nr. IX-89
10 priedėlis
VALSTYBĖS INVESTICIJŲ 2001–2003 METŲ PROGRAMA
(pagal investavimo sritis)
Lietuvos Respublikos valstybės remiamų programų investicijų projektams įgyvendinti 2001–2003 metams planuojamos šios Lietuvos Respublikos valstybės biudžeto, Privatizavim […]
tūkst. Lt
Sritis
2001 metams iš viso
Iš jų
2002
2003
valstybės biudžetas
Privatiza-vimo fondas
valstybės vardu gaunamos paskolos
Paskolos, gaunamos su valstybės garantija
metams iš viso
metams iš viso
1305587
349845
227000
410000
318742
1103526
990596
Iš jų:
švietimas
131467
21354
28113
82000
50330
55436
mokslas ir studijos
52051
30051
2000
20000
17300
18996
narystė Europos Sąjungoje
33700
32700
1000
8342
10630
krašto apsaugos plėtra ir integracija į NATO
249820
54082
66738
90000
39000
338400
394200
tolesnis verslo sąlygų gerinimas
2336
636
1700
240
336
informa-tika
78316
53846
8200
6830
9440
31061
34771
Energetika
90450
38500
51950
106323
71188
Transpor-tas ir ryšiai
192294
4084
4000
39344
144866
191507
64508
Kultūra
21022
7655
13367
13378
17428
Socialinė apsauga
28169
14129
2920
11120
15231
20250
Sveikatos apsauga
96626
32127
15499
49000
105610
49368
Teisėsauga
52560
3080
14570
2000
32910
14740
17677
Teisėtvarka
48309
25081
12344
10884
18221
25283
Aplinkos apsauga ir urba-nistika
146354
9960
41496
54322
40576
121600
147159
žemės ūkis
56678
49479
7199
45329
47975
Valstybės valdymas ir kita veikla
25435
11581
7854
6000
25914
15391
__________________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
2001 METŲ VALSTYBĖS BIUDŽETO IR SAVIVALDYBIŲ BIUDŽETŲ FINANSINIŲ RODIKLIŲ PATVIRTINIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
2001 METŲ VALSTYBĖS BIUDŽETO IR SAVIVALDYBIŲ BIUDŽETŲ FINANSINIŲ RODIKLIŲ PATVIRTINIMO ĮSTATYMO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
*** Pabaiga ***
Lietuvos Respublikos Konstitucinio Teismo nutarimai:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2002-01-14, Žin., 2002, Nr. 5-186 (2002-01-18)
DĖL LIETUVOS RESPUBLIKOS 2001 METŲ VALSTYBĖS BIUDŽETO IR SAVIVALDYBIŲ BIUDŽETŲ FINANSINIŲ RODIKLIŲ PATVIRTINIMO ĮSTATYMO (2000 M. GRUODŽIO 19 D. REDAKCIJA), LIETUVOS RESP […]
Šio nutarimo atitaisymas skelbtas: Žin., 2011, Nr. 33 (2011-03-19)
*** Pabaiga ***
Redagavo: Aušrinė Trapinskienė (2007-09-27)
[email protected]

### 8290c45f2f94
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2001 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos visuomenės informavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
48 straipsnis. Lietuvos radijo ir televizijos komisijos kompetencija
1. Komisija:
1) kartu su Ryšių reguliavimo tarnyba rengia ir tvirtina radijo dažnių skyrimo radijo ir televizijos programoms transliuoti ir siųsti planą;
2) teikia Vyriausybės įgaliotai institucijai tvirtinti Transliavimo veiklos ir retransliuojamo turinio licencijavimo taisykles;
3) šiame įstatyme ir Transliavimo veiklos ir retransliuojamo turinio licencijavimo taisyklėse nustatyta tvarka skelbia ir vykdo konkursus transliavimo licencijoms ir (ar) […]
4) suderinusi su Vyriausybės įgaliota institucija, tvirtina metinės įmokos dydžio nustatymo tvarkos aprašą;
5) šiame įstatyme nustatytais atvejais, taip pat Komisijai pakeitus licencijoje (leidime) nustatytą licencijuojamos radijo ir (ar) televizijos programų transliavimo ar re […]
6) nustato užsakomųjų audiovizualinės žiniasklaidos paslaugų, dalijimosi vaizdo medžiaga platformos paslaugų teikėjų pranešimo registravimo tvarką;
7) prižiūri, kaip transliuotojai, retransliuotojai, kiti asmenys, teikiantys Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų programų platinimo inte […]
8) tvirtina taisykles dėl retransliuotojų ir kitų asmenų, teikiančių Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų programų platinimo internete pa […]
9) prižiūri, kaip radijo ir (ar) televizijos programų transliuotojai, retransliuotojai, kiti asmenys, teikiantys Lietuvos Respublikos vartotojams televizijos programų ir  […]
10) pagal Komisijos nustatytą tvarką nagrinėja vartotojų skundus dėl radijo ir (ar) televizijos programų transliuotojų, užsakomųjų audiovizualinės žiniasklaidos paslaugų  […]
11) gavusi motyvuotą prašymą šio įstatymo 19 straipsnio 5 ar 6 dalyje nurodytu pagrindu arba atlikusi tyrimą, arba šio įstatymo 50 straipsnio 1 dalies 4, 7, 8 punktuose n […]
12) pagal savo kompetenciją prižiūri, kaip įgyvendinamos Nepilnamečių apsaugos nuo neigiamo viešosios informacijos poveikio įstatymo nuostatos;
13) nustato įstatymų ir Europos Sąjungos teisės aktų reikalavimų, keliamų radijo ir (ar) televizijos programų sandarai ir turiniui, komerciniams audiovizualiniams praneši […]
14) prižiūri, kaip televizijos programų transliuotojai, užsakomųjų audiovizualinės žiniasklaidos paslaugų teikėjai laikosi šio įstatymo nuostatų dėl Europos kūrinių ir ne […]
15) teikia siūlymus dėl radijo ir (ar) televizijos programų transliuotojų, retransliuotojų, kitų asmenų, teikiančių Lietuvos Respublikos vartotojams televizijos programų  […]
16) kreipiasi į pirmosios instancijos administracinį teismą dėl neteisėtai vykdomos transliavimo, užsakomųjų audiovizualinės žiniasklaidos paslaugų, dalijimosi vaizdo med […]
17) šio įstatymo nustatyta tvarka stabdo užsienio valstybių audiovizualinės žiniasklaidos paslaugų teikėjų parengtų paslaugų teikimą Lietuvos Respublikos teritorijoje;
18) kaupia aktualią informaciją apie radijo ir (ar) televizijos programų transliuotojus, retransliuotojus, kitus asmenis, teikiančius Lietuvos Respublikos vartotojams tel […]
19) konsultuojasi ir keičiasi informacija su kompetentingomis užsienio valstybių ir tarptautinėmis institucijomis dėl radijo ir (ar) televizijos programų transliuotojų, r […]
20) kas 2 metus parengia ir teikia Seimui analitinę apžvalgą apie Lietuvos audiovizualinės politikos įgyvendinimą, audiovizualinės žiniasklaidos paslaugų raidą, pateikia  […]
21) bendradarbiauja su kitų Europos Sąjungos valstybių narių ir užsienio valstybių tokias pačias funkcijas atliekančiomis institucijomis, pagal savo kompetenciją atstovau […]
22) nustato transliuojamų, retransliuojamų radijo ir (ar) televizijos programų, televizijos programų ir (ar) atskirų programų, platinamų internete, užsakomųjų audiovizual […]
23) pagal kompetenciją įgyvendina Reglamentą (ES) 2017/2394;
24) informuoja Europos Komisiją apie nustatytus reikalavimus audiovizualinės žiniasklaidos paslaugų ir dalijimosi vaizdo medžiaga platformos paslaugų teikėjams, kai šie r […]
25) teikia Europos Komisijai Lietuvos Respublikos jurisdikcijai priklausančių audiovizualinės žiniasklaidos paslaugų, dalijimosi vaizdo medžiaga platformos paslaugų teikė […]
26) gavusi informaciją, kad Lietuvos Respublikos jurisdikcijai priklausančio audiovizualinės žiniasklaidos paslaugų teikėjo paslaugos bus visiškai ar daugiausia skirtos k […]
27) atlieka kitas įstatymų ir kitų teisės aktų nustatytas funkcijas.
2. Komisija radijo ir (ar) televizijos programų transliuotojams, retransliuotojams, kitiems asmenims, teikiantiems Lietuvos Respublikos vartotojams televizijos programų i […]
1) už šio įstatymo 19 straipsnio 1 dalyje nurodytos neskelbtinos informacijos paskelbimą, teikimą skleisti ir skleidimą – taikyti įspėjimą arba šio straipsnio 3 dalyje nu […]
2) už šio įstatymo 33 straipsnio 12 dalies 1 ir 2 punktuose, taip pat šio įstatymo 34^1 straipsnyje nurodytų Komisijos sprendimų nevykdymą – taikyti šio straipsnio 3 daly […]
3) Administracinių nusižengimų kodekso nustatytais atvejais skirti administracines nuobaudas;
4) už Nepilnamečių apsaugos nuo neigiamo viešosios informacijos poveikio įstatyme nustatytos informacijos paskelbimą skirti įspėjimą arba Administracinių nusižengimų kode […]
5) šio įstatymo nustatytais atvejais sustabdyti arba panaikinti transliavimo licencijos ir (ar) retransliuojamo turinio licencijos galiojimą;
6) šio straipsnio 4 ir 5 dalyse nustatytais atvejais kreiptis į pirmosios instancijos administracinį teismą dėl nelicencijuojamos transliavimo, retransliavimo, televizijo […]
3. Transliuotojui, užsakomųjų audiovizualinės žiniasklaidos paslaugų teikėjui už šio įstatymo 19 straipsnio 1 dalyje nurodytos informacijos paskelbimą, o retransliuotojui […]
4. Komisija turi teisę kreiptis į pirmosios instancijos administracinį teismą dėl nelicencijuojamos transliavimo, retransliavimo, televizijos programų ir (ar) atskirų pro […]
1) transliuotojas, retransliuotojas, kitas asmuo, teikiantis Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų programų platinimo internete paslaugas, […]
2) po šio straipsnio 3 dalyje nurodytos baudos skyrimo ar kitų šiame įstatyme nustatytų poveikio priemonių taikymo už Komisijos sprendimų nevykdymą transliuotojas, retran […]
3) transliuotojas, retransliuotojas, kitas asmuo, teikiantis Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų programų platinimo internete paslaugas, […]
5. Komisija turi teisę kreiptis į pirmosios instancijos administracinį teismą dėl transliavimo, retransliavimo, televizijos programų ir (ar) atskirų programų platinimo in […]
1) transliuotojas, retransliuotojas, kitas asmuo, teikiantis Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų programų platinimo internete paslaugas, […]
2) asmenys, vykdantys nelicencijuojamą radijo ir (ar) televizijos programų transliavimo veiklą, teikiantys Lietuvos Respublikos vartotojams televizijos programų ir (ar) a […]
6. Komisija, atlikusi tyrimą ir nustačiusi, kad užsakomųjų audiovizualinės žiniasklaidos paslaugų teikėjai, asmenys, vykdantys nelicencijuojamą televizijos programų trans […]
7. Neteko galios nuo 2024-05-01
8. Neteko galios nuo 2024-05-01
9. Komisija, įstatymų nustatyta tvarka taikydama poveikio priemones radijo ir (ar) televizijos programų transliuotojams, retransliuotojams, kitiems asmenims, teikiantiems […]
1) pažeidimo ar Komisijos sprendimo nevykdymo pavojingumą;
2) pažeidimo ar Komisijos sprendimo nevykdymo trukmę;
3) pažeidimo ar Komisijos sprendimo nevykdymo pasekmes;
4) transliuotojo, retransliuotojo, kito asmens, teikiančio Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų programų platinimo internete paslaugas, u […]
10. Atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad transliuotojas, retransliuotojas, kitas asmuo, teikiantis Lietuvos Respublikos vartotojams televizijos progra […]
11. Atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad transliuotojas, retransliuotojas, kitas asmuo, teikiantis Lietuvos Respublikos vartotojams televizijos program […]
12. Konkretus baudos dydis nustatomas įvertinus šio straipsnio 9, 10, 11 dalyse nurodytas aplinkybes. Jeigu yra atsakomybę lengvinančių aplinkybių, baudos dydis mažinamas […]
13. Komisija sprendimą dėl šio straipsnio 2, 3, 4, 5 dalyse nurodytų poveikio priemonių taikymo kitais negu šio įstatymo 19 straipsnio 5 dalyje nurodytais atvejais turi p […]
14. Baigus tyrimą, šio įstatymo pažeidimu įtariamiems asmenims sudaroma galimybė susipažinti su tyrimo bylos medžiaga, išskyrus atvejus, kai Komisija motyvuotai nusprendž […]
15. Prieš Komisijai priimant sprendimą dėl šio įstatymo pažeidimo, pažeidimu įtariami asmenys ir kiti suinteresuoti asmenys turi teisę duoti paaiškinimus ir būti išklausy […]
16. Komisijos posėdžiai, kurių metu išklausomi pažeidimu įtariami asmenys ir kiti suinteresuoti asmenys, yra vieši. Komisija savo iniciatyva, pažeidimu įtariamų asmenų ar […]
17. Laikoma, kad pažeidimu įtariami asmenys ir kiti suinteresuoti asmenys buvo išklausyti, kai yra duomenų, kad jiems buvo tinkamai pranešta apie Komisijos posėdžio vietą […]
18. Komisijos sprendimai dėl baudos paskyrimo gali būti skundžiami pirmosios instancijos administraciniam teismui. Nurodytų Komisijos sprendimų apskundimas nestabdo šių s […]
19. Radijo ir (ar) televizijos programų transliuotojas, retransliuotojas, kitas asmuo, teikiantis Lietuvos Respublikos vartotojams televizijos programų ir (ar) atskirų pr […]
20. Šio straipsnio 4 ir 5 dalyse numatytais atvejais kreipdamasi į pirmosios instancijos administracinį teismą, Komisija pateikia teismui objektyviais duomenimis (faktais […]
>>> 21. Atlikdama šio straipsnio 1 dalies 9 punkte nustatytas funkcijas, Komisija gali kreiptis dėl išvadų į žurnalistų etikos inspektorių dėl viešosios informacijos priskyrimo informacijos, kuri daro neigiamą poveikį nepilnamečių fiziniam, protiniam ar doroviniam vystymuisi, kategorijai, jeigu Komisijos nariams kyla abejonių vertinant viešosios informacijos žalą nepilnamečių fiziniam, protiniam ar doroviniam vystymuisi arba tokios viešosios informacijos vertinimas reikalauja specialių žinių. Gavęs tokį paklausimą, žurnalistų etikos inspektorius privalo per 10 darbo dienų pateikti Komisijai savo arba Žurnalistų etikos inspektoriaus tarnybos ekspertų išvadas prašomu klausimu.
22. Komisija, atlikdama jai teisės aktais nustatytas funkcijas, turi teisę:
1) neatlygintinai gauti iš radijo ir (ar) televizijos programų transliuotojų, retransliuotojų, kitų asmenų, teikiančių Lietuvos Respublikos vartotojams televizijos progra […]
2) gauti iš radijo ir (ar) televizijos programų transliuotojų, retransliuotojų, kitų asmenų, teikiančių Lietuvos Respublikos vartotojams televizijos programų ir (ar) atsk […]
3) pasitelkti policiją, atliekant patikrinimus dėl galimai neteisėtai vykdomos transliavimo, retransliavimo, televizijos programų ir (ar) atskirų programų platinimo inter […]
4) radijo ir (ar) televizijos programų ar atskirų programų stebėsenos tikslais stebėti radijo ir (ar) televizijos programas ar atskiras programas prijungiant galinius įre […]
5) gavusi teismo leidimą, atlikti patikrinimus vietoje;
6) sudaryti komisijas, darbo grupes teisės aktų projektams rengti ar kitiems Komisijos kompetencijos klausimams spręsti, įtraukti į jas kitų institucijų (suderinus su jų  […]
7) pagal savo kompetenciją kaip kompetentinga institucija, vadovaudamasi Reglamentu (ES) 2017/2394, dalyvauti kuriant ir vykdant šiuo reglamentu nustatytą bendradarbiavim […]
8) organizuoti pasitarimus, konferencijas ir kitus renginius;
9) sudaryti sutartis, prisiimti įsipareigojimus, turėti kitokių civilinių teisių ir pareigų, jeigu tai neprieštarauja Lietuvos Respublikos įstatymams;
10) turėti kitų šio įstatymo, tiesiogiai taikomų Europos Sąjungos teisės aktų, reglamentuojančių transliavimo ir retransliavimo veiklą, Reglamento (ES) 2017/2394 ir kitų  […]

### 055cae4b38c8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

---

## Lietuvos Respublikos energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
21 straipsnis. Energetikos veiklos licencijų, leidimų ir atestatų išdavimas, galiojimo sustabdymas, galiojimo sustabdymo panaikinimas, galiojimo panaikinimas ir keitimas
1. Asmuo, siekiantis gauti energetikos veiklos licenciją, leidimą ar atestatą, teisės aktų nustatyta tvarka pateikia licencijas, leidimus ar atestatus išduodančiai instit […]
2. Jeigu į tinkamai pateiktą prašymą išduoti licenciją, leidimą ar atestatą neatsakoma per šio straipsnio 1 dalyje nurodytą terminą, laikoma, kad yra priimtas teigiamas s […]
3. Šio straipsnio 2 dalyje nustatyta sąlyga netaikoma, kai vyksta teisminiai ginčai su trečiaisiais asmenimis dėl licencijuojamos veiklos sąlygų (teritorijos) arba kai yr […]
>>> 4. Už reguliuojamosios veiklos sąlygų ir (ar) reikalavimų pažeidimus energetikos įmonė, turinti energetikos veiklos licenciją, leidimą ar atestatą, teisės aktų nustatyta tvarka įspėjama apie galimą licencijos, leidimo ar atestato galiojimo sustabdymą šio straipsnio [[5 dalyje]] nustatytais pagrindais arba licencijos, leidimo ar atestato galiojimo panaikinimą šio straipsnio 7 dalyje nustatytais pagrindais ir nustatomas laikotarpis, per kurį turi būti pašalinti nurodyti reguliuojamosios veiklos pažeidimai. Šis laikotarpis negali būti ilgesnis kaip 30 kalendorinių dienų, išskyrus atvejus, kai dėl objektyvių priežasčių pažeidimui pašalinti reikia ilgesnio laikotarpio. Šio straipsnio 5 dalies 5 punkte nurodytu atveju, taip pat už reguliuojamosios veiklos sąlygų ir (ar) reikalavimų pažeidimus, nurodytus šio straipsnio 5 dalies 6, 9 ar 10 punkte, energetikos įmonei energetikos veiklos licencijos, leidimo ar atestato galiojimas stabdomas nedelsiant, ne vėliau kaip per 3 darbo dienas nuo pažeidimų nustatymo dienos, o už pažeidimus, nurodytus šio straipsnio 5 dalies 7 ir 11 punktuose, – ne vėliau kaip per vieną darbo dieną nuo pažeidimų nustatymo arba energetikos įmonės pranešimo apie įsiteisėjusios teismo nutarties iškelti bankroto bylą ar apie kreditorių susirinkimo nutarimo dėl bankroto procedūros atlikimo ne teismo tvarka gavimo dienos. Už reguliuojamosios veiklos sąlygų ir (ar) reikalavimų pažeidimus, nurodytus šio straipsnio 7 dalies 10, 11 ar 12 punkte, energetikos įmonei energetikos veiklos licencijos, leidimo ar atestato galiojimas panaikinamas nedelsiant, ne vėliau kaip per vieną darbo dieną nuo pažeidimų nustatymo dienos. Už reguliuojamosios veiklos sąlygų ir (ar) reikalavimų pažeidimą, nurodytą šio straipsnio 7 dalies 13 punkte, nepriklausomas elektros energijos tiekėjas įspėjamas apie galimą leidimo galiojimo panaikinimą šio straipsnio 7 dalies 13 punkte nustatytu pagrindu ir nustatomas ne ilgesnis kaip 3 mėnesių laikotarpis nuo įspėjimo gavimo dienos, per kurį turi būti pašalintas nurodytas reguliuojamosios veiklos pažeidimas.
5. Licencijos, leidimo ar atestato galiojimas, įvertinus šio ir kitų įstatymų nustatytus reikalavimus, taikomus licencijai, leidimui ar atestatui gauti, juos išduodančios […]
1) išdavus licenciją, leidimą ar atestatą, paaiškėja, kad prašyme išduoti licenciją, leidimą ar atestatą arba deklaracijoje pateikti klaidingi duomenys, ir po įspėjimo pe […]
2) energetikos įmonė per kalendorinius metus pažeidžia nustatytas reguliuojamosios veiklos sąlygas ir apie galimą licencijos, leidimo ar atestato galiojimo sustabdymą ene […]
3) energetikos įmonės technologiniai, finansiniai ir (ar) vadybiniai pajėgumai neleidžia vykdyti reguliuojamosios veiklos, apie galimą licencijos, leidimo ar atestato gal […]
4) paaiškėja, kad fizinis asmuo, turintis leidimą, ar juridinio asmens, turinčio leidimą, vadovas, savininkas ir (ar) juridinio asmens dalyvis – fizinis asmuo, turintis n […]
5) energetikos įmonė pateikia prašymą sustabdyti licencijos, leidimo ar atestato galiojimą;
6) paaiškėja, kad asmens, turinčio leidimą verstis didmenine prekyba nefasuotais naftos produktais, mokestinių nepriemokų ir (ar) pradelstų įsipareigojimų bendra suma val […]
7) atliekant priežiūros veiksmus naftos produktų prekyba besiverčiančiose įmonėse, randama neregistruotų talpyklų, vamzdynais sujungtų su registruotomis talpyklomis, nepl […]
8) paaiškėja, kad asmuo, kuris turi elektros įrenginių įrengimo atestatą ir (ar) gamtinių dujų įrenginių įrengimo atestatą, vykdo atestatuose nurodytą veiklą neturėdamas  […]
9) paaiškėja, kad asmuo, turintis leidimą verstis didmenine prekyba nefasuotais naftos produktais, neturi šio įstatymo 24 straipsnio 8 ar 9 dalyje nustatyto dydžio prievo […]
10) paaiškėja, kad asmuo, turintis leidimą verstis didmenine prekyba nefasuotais naftos produktais, neatitinka minimalių patikimo mokesčių mokėtojo kriterijų, nustatytų L […]
11) paaiškėja, kad asmuo, turintis licenciją vykdyti visuomeninio elektros energijos tiekimo veiklą, ar asmuo, turintis leidimą vykdyti nepriklausomo elektros energijos t […]
5^1. Elektros energetikos įstatymo 16 straipsnio 1 dalies 2 ir 3 ir 8 ir 9 punktuose nurodytų leidimų, kurių galiojimas sustabdomas šio straipsnio 5 dalyje numatytais pag […]
6. Kai energetikos įmonė nustatyta tvarka pateikia dokumentus, įrodančius, kad pažeidimai pašalinti, licenciją, leidimą ar atestatą išduodančios institucijos sprendimu ne […]
7. Licencijos, leidimo ir (ar) atestato galiojimas, įvertinus šio ir kitų įstatymų nustatytus reikalavimus, taikomus licencijai, leidimui ar atestatui gauti, juos išduoda […]
1) energetikos įmonė, kurios licencijos, leidimo ar atestato galiojimas jau buvo sustabdytas, pakartotinai per 12 mėnesių nuo jai išduotos licencijos, leidimo ar atestato […]
2) energetikos įmonė, kurios licencijos, leidimo ar atestato galiojimas sustabdytas, nepašalino reguliuojamosios veiklos sąlygų pažeidimų per licenciją, leidimą ar atesta […]
3) energetikos įmonė, kurios licencijos, leidimo ar atestato galiojimas sustabdytas, vykdo licencijoje, leidime ar atestate nurodytą veiklą;
4) licenciją, leidimą ar atestatą turintis juridinis asmuo pasibaigė jį likvidavus ar reorganizavus;
5) energetikos įmonė daugiau kaip vienus metus arba ilgesnį (bet ne ilgesnį kaip treji metai) terminą, jeigu šis terminas yra nustatytas atskirus energetikos sektorius re […]
6) energetikos įmonė, turinti leidimą verstis mažmenine prekyba nefasuotais naftos produktais, nuosavybės teisę į degalinę perduoda kitiems asmenims arba pasibaigia sutar […]
7) energetikos įmonė pateikė prašymą panaikinti licencijos, leidimo ar atestato galiojimą;
8) fizinis asmuo, turėjęs licenciją, leidimą ar atestatą, miršta;
9) energetikos įmonė deklaracijoje pateikė klaidingus duomenis;
10) paaiškėja aplinkybės dėl leidimo importuoti elektros energiją iš valstybių, kurios nėra valstybės narės, galiojimo panaikinimo, nustatytos Būtinųjų priemonių, skirtų  […]
11) įsiteisėja teismo nutartis energetikos įmonei – juridiniam asmeniui – iškelti bankroto bylą arba kreditorių susirinkimas priima nutarimą energetikos įmonei – juridini […]
12) įsiteisėja teismo nutartis fiziniam asmeniui, turėjusiam licenciją, leidimą ar atestatą, iškelti bankroto bylą, tačiau jis per 10 darbo dienų nuo teismo nutarties įsi […]
13) nepriklausomas elektros energijos tiekėjas neatitinka Elektros energetikos įstatymo 46 straipsnio 6 dalies 1 punkte nurodyto reikalavimo.
8. Išduoti licencijos, leidimai ar atestatai gali būti keičiami juos išdavusios institucijos iniciatyva, kai pasikeičia įstatymų nustatyti reikalavimai, taikomi reguliuoj […]
9. Už licencijos, leidimo ar atestato išdavimą ar jų pakeitimą mokama Vyriausybės nustatyto dydžio valstybės rinkliava.
10. Valstybinės priežiūros ir (ar) kontrolės institucijos įstatymų nustatyta tvarka pagal kompetenciją kontroliuoja licencijas, leidimus ar atestatus turinčių energetikos […]

### 002a8af32295
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 21 str. 4 d. siunčia į 21 str. 5 d., o 21 str. 5 d. 2 p. ( energetikos įstatymas) siunčia atgal į 21 str. 4 d.
Reference: „5 dalyje“ at 21 str. 4 d.
The other provision (21 str. 5 d. 2 p.): 2) energetikos įmonė per kalendorinius metus pažeidžia nustatytas reguliuojamosios veiklos sąlygas ir apie galimą licencijos, leidimo ar atestato galiojimo sustabdymą energetikos įmonė buvo įspėta šio straipsnio 4 dalyje nustatyta tvarka, bet per licenciją, leidimą ar atestatą išduodančios institucijos nustatytą laikotarpį nepašalino nurodytų pažeidimų;
Adopted / register number of the citing law: Lietuvos Respublikos energetikos įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
19 straipsnis. Valstybės kontrolės darbuotojų statusas
>>> 1. Valstybės kontrolieriui ir valstybės kontrolieriaus pavaduotojams kiti įstatymai taikomi tiek, kiek jų statuso nereglamentuoja šis įstatymas. Su valstybės kontrolieriumi ir valstybės kontrolieriaus pavaduotojais darbo sutartys nesudaromos. Valstybės kontrolieriaus ir valstybės kontrolieriaus pavaduotojų pareigos nesuderinamos su jokiomis kitomis renkamomis ar skiriamomis pareigomis valstybės ir savivaldybių institucijose ir įstaigose, taip pat su darbu juridiniuose asmenyse. Valstybės kontrolierius ir valstybės kontrolieriaus pavaduotojai negali gauti kito atlyginimo, išskyrus jiems nustatytą atlyginimą pagal einamas pareigas ir užmokestį už mokslinį ir pedagoginį darbą aukštosiose mokyklose ar kvalifikacijos tobulinimo įstaigose, už neformalųjį suaugusiųjų švietimą bei autorinį atlyginimą už kūrybinį darbą.
2. Su Valstybės kontrolės darbuotojais, išskyrus šio straipsnio 1 dalyje nurodytuosius, sudaromos darbo sutartys. Valstybės kontrolės darbuotojai gali dirbti tik Valstybės kontrolėje. Turint valstybės kontrolieriaus sutikimą, Valstybės kontrolės darbuotojams galima dirbti ir kitur, jeigu tai nesukelia viešųjų ir privačių interesų konflikto, nesudaro prielaidų darbą Valstybės kontrolėje panaudoti asmeniniais interesais, nediskredituoja Valstybės kontrolės autoriteto, nekliudo asmeniui, einančiam Valstybės kontrolės darbuotojo pareigas, tinkamai atlikti nustatytas funkcijas, taip pat kai tai nėra darbas tose įmonėse, įstaigose, organizacijose, kuriose Valstybės kontrolės darbuotojas gali atlikti audito procedūras ar kitą Valstybės kontrolės veiklą, ir kai nėra kitų aplinkybių, dėl kurių Valstybės kontrolės darbuotojai negali dirbti kito darbo ir gauti atlyginimo.
3. Valstybės kontrolės darbuotojai turi darbuotojo pažymėjimą. Valstybės kontrolės darbuotojo pažymėjimo formą, išdavimo ir naudojimo tvarkos aprašą tvirtina valstybės kontrolierius.
>>> 4. Valstybės kontrolės darbuotojų darbo santykius nustato Darbo kodeksas, šis ir kiti darbo santykius reglamentuojantys teisės aktai. Valstybės kontrolieriui ir jo pavaduotojams darbo santykius ir socialines garantijas reglamentuojantys įstatymai ir kiti teisės aktai taikomi tiek, kiek jų statuso ir socialinių garantijų nereglamentuoja šis įstatymas.

### 774d53bf4958
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### e371ef2f9a6c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos dimisijos karių laipsnių suteikimo ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir prieškario Lietuvos kariuomenė
Citing article, whole:
3 straipsnis. Karių laipsnių suteikimas Lietuvos kariuomenės kariams ir kariūnams (aspirantams)
>>> 1. Lietuvos kariuomenėje iki 1940 m. spalio 28 d. tarnavusiems arba karo mokymo įstaigose besimokiusiems kariams, kariūnams (aspirantams), kuriems pirmieji (aukštesni) karių laipsniai nebuvo suteikti tuo metu nustatyta tvarka dėl Lietuvos valstybės okupacijos ir Lietuvos kariuomenės likvidavimo 1940 m. spalio 28 d., suteikiami pirmieji (aukštesni) karių laipsniai, atitinkantys jų Lietuvos kariuomenėje eitas paskutines pareigas arba baigus karo mokymo įstaigą suteikiamą kario laipsnį.
2. Karių laipsniai, kurie Lietuvos kariuomenės kariams ir kariūnams (aspirantams) nebuvo suteikti dėl šio straipsnio 1 dalyje nustatytų priežasčių, prilyginami Lietuvos Respublikos sausumos ir karinių oro pajėgų karių laipsniams Pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymo 2 straipsnio 1 dalyje nustatyta tvarka.

### xff2c2f878f9
Tool says: a time limit has passed.
Details: terminas 1940-10-28 ankstesnis už priėmimo datą 1998-04-07 | limit: 1940-10-28, adopted: 1998-04-07
Adopted / register number of the citing law: Lietuvos Respublikos dimisijos karių laipsnių suteikimo ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir prieškario Lietuvos kariuomenės kariams įstatymas

---

## Lietuvos Respublikos laukinių augalų ir grybų įstatymas
Citing article, whole:
9 straipsnis. Invazinių rūšių kontrolės taryba
1. Invazinių rūšių kontrolės taryba teikia pasiūlymus Aplinkos ministerijai, Aplinkos ministerijos įgaliotoms institucijoms, koordinuojančioms ir įgyvendinančioms invazinių rūšių valdymą ir kontrolę, laukinių augalų, grybų bei jų hibridų naudojimą ir kontrolę, dėl invazinių rūšių plitimo prevencijos, mokslinių tyrimų ir eksperimentinės plėtros, invazinių rūšių valdymo ir veiksmų planų, gausos reguliavimo ir naikinimo priemonių ir programų kūrimo ir įgyvendinimo, dėl teisės aktų, susijusių su invazinėmis rūšimis, rengimo, pakeitimo ar papildymo, teikia rekomendacijas, pasiūlymus ir išvadas dėl laukinių augalų, grybų bei jų hibridų perkėlimo, introdukcijos ir reintrodukcijos, taip pat teikia pasiūlymus dėl invazinių rūšių įvežimo į Lietuvos Respubliką ir jų naudojimo.
>>> 2. Invazinių rūšių kontrolės tarybą sudaro Aplinkos ministerijos ir jos įgaliotų institucijų, Lietuvos Respublikos sveikatos apsaugos ministerijos ar jos įgaliotos institucijos, Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos, Valstybinės maisto ir veterinarijos tarnybos, Žemės ūkio ministerijos, Žuvininkystės tarnybos prie Lietuvos Respublikos žemės ūkio ministerijos, mokslo ir studijų institucijų atstovai.

### 4ac114f4557b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos laukinių augalų ir grybų įstatymas

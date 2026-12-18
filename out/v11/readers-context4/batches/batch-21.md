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

## Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas
Citing article, long: the part in question whole, the rest shortened:
114 straipsnis. Įstatymo įsigaliojimas, galiojimas ir įgyvendinimas
1. Šis įstatymas, išskyrus šio įstatymo 31 straipsnio 6 dalį, 100 straipsnio 8 dalį, 101 straipsnio 1 dalies 11 punktą, 104 straipsnį ir šio straipsnio 3, 4 ir 7 dalis, į […]
2. Šio įstatymo 31 straipsnio 6 dalis ir 100 straipsnio 8 dalis įsigalioja 2023 m. sausio 1 d.
>>> 3. Šio įstatymo 101 straipsnio 1 dalies 11 punkte nurodytą ataskaitą Viešųjų pirkimų tarnyba pirmą kartą Europos Komisijai pateikia iki 2017 m. balandžio 18 d.
4. Kompetentingos institucijos iki 2017 m. birželio 30 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
5. Iki 2017 m. birželio 30 d. pradėtos pirkimų procedūros tęsiamos, sudarytų preliminariųjų sutarčių pagrindu atnaujintas tiekėjų varžymasis atliekamas, pradėtų pirkimų a […]
6. Iki 2017 m. birželio 30 d. sudarytos pirkimo sutartys ir preliminariosios sutartys keičiamos vadovaujantis šio įstatymo 97 straipsnio nuostatomis. Pažeidus šias nuosta […]
7. 2023 m. sausio 1 d. įsigalioja tokia šio įstatymo 37 straipsnio 2 dalies redakcija:
„2. Atliekant mažos vertės pirkimus taikomos šio įstatymo I skyriaus, 38, 44, 47 straipsnių, 68 straipsnio 1 dalies, 90 straipsnio, 94 straipsnio 5, 6, 7 ir 9 dalių, 99 s […]
8. 2018 m. sausio 1 d. įsigalioja tokia šio įstatymo 64 straipsnio 1 dalies 1 punkto a papunkčio redakcija:
„a) techninius pranašumus, estetines ir funkcines charakteristikas, prieinamumą, tinkamumą visiems vartotojams, socialines, aplinkosaugines ir inovatyvias charakteristika […]
9. Iki šio įstatymo įsigaliojimo sudarytiems vidaus sandoriams taikomi jų sudarymo metu galioję reikalavimai. Tokie vidaus sandoriai galioja iki vidaus sandorio sutarties […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
1 priedas
LIETUVoS RESPUBLIKOS
Pirkimų, atliekamų vandentvarkos, energetikos, transporto Ar pašto paslaugų sritIeS PERKANČIŲJŲ SUBJEKTŲ, ĮSTATYMO 2 STRAIPSNIO 3 DALIES 1 PUNKTE NURODYTŲ VEIKLOS RŪŠIŲ S […]
Eil.
Nr.
Veiklos rūšys pagal Europos Bendrijos statistinį ekonominės veiklos rūšių klasifikatorių (NACE 1 red.)
Bendrojo viešųjų pirkimų žodyno (BVPŽ) kodas
F SEKCIJA
STATYBA
Skyrius
Grupė
Klasė
Pavadinimas
Pastabos
1.
45
Statyba
Šis skyrius apima naujų pastatų statybą ir darbus, atnaujinimą ir įprastus remonto darbus.
45000000
2.
45.1
Statybvietės paruošimas
45100000
3.
45.11
Pastatų nugriovimas, išardymas; grunto pervežimas
Ši klasė apima:
– pastatų ir kitų statinių nugriovimą,
– statybviečių valymą,
– grunto pervežimą: iškasimą, užkasimą, statybvietės išlyginimą, griovių kasimą, akmenų pašalinimą, sprogdinimą ir t. t.,
– vietovės paruošimą kasybos darbams: nuodangos pašalinimą ir kitokį statybviečių bei kasybos darbų plėtojimą bei ruošimą.
Ši klasė taip pat apima:
– statybviečių drenažą,
– žemės ir miškų ūkio paskirties naudmenų drenažą.
45110000
4.
45.12
Žvalgomasis gręžimas
Ši klasė apima žvalgomąjį gręžimą ir gręžinių atrinkimą statybinėms, geofizinėms, geologinėms ar panašioms reikmėms.
Ši klasė neapima:
– naftos ir gamtinių dujų pramoninės gavybos gręžinių gręžimo (žr. 11.20),
– vandens gręžinių gręžimo (žr. 45.25),
– šachtų įrengimo (žr. 45.25),
– naftos ir gamtinių dujų telkinių žvalgymo, geofizinių, geologinių ir seisminių matavimų (žr. 74.20).
45120000
5.
45.2
Pastatų ar jų dalių statyba; civilinė inžinerija
45200000
6.
45.21
Bendroji pastatų statyba ir civilinės inžinerijos darbai
Ši klasė apima:
– visų rūšių pastatų statybą, civilinės inžinerijos statinių statybą:
– tiltus, įskaitant tuos, kurie skirti estakadinėms magistralėms, viadukams, tuneliams ir požeminėms perėjoms,
– ilgų nuotolių vamzdynus ir elektros linijas,
– miesto vamzdynų, miesto komunikacijų ir elektros linijas,
– papildomus miesto darbus,
– surenkamų statinių statymą ir įrengimą statybvietėje.
Ši klasė neapima:
– paslaugų, susijusių su naftos ir gamtinių dujų gavyba (žr. 11.20),
– surenkamų statinių, kurių dalys nėra betoninės ir yra pačių pagamintos, įrengimo statybvietėje (žr. 20, 26 ir 28 skyrius),
– stadionų, plaukimo baseinų, sporto salių, teniso ir golfo aikštelių ir kitų sportui skirtų įrenginių statybos darbų (išskyrus pastatų statybos darbus) (žr. 45.23),
– pastatų įrengimo (žr. 45.3),
– pastatų apdailos (žr. 45.4),
– architektūrinės ir inžinerinės veiklos (žr. 74.20),
– statybos projektų valdymo (žr. 74.20).
45210000
(išskyrus
45213316),
45220000,
45231000,
45232000
7.
45.22
Stogų dangos ir stogo konstrukcijų įrengimas
Ši klasė apima:
– stogų įrengimą,
– stogo dangų įrengimą,
– sandarinimą.
45261000
8.
45.23
Automagist-ralių, kelių tiesimas, aerodromų ir sporto įrenginių statyba
Ši klasė apima:
– automagistralių, gatvių, kelių, kitų transporto ir pėsčiųjų kelių statybą,
– geležinkelių statybą,
– oro uosto pakilimo takų statybą,
– stadionų, plaukimo baseinų, sporto salių, teniso ir golfo aikštelių statybą ir kitų sportui skirtų įrenginių statybos darbus (išskyrus pastatų statybos darbus),
– kelių ir stovėjimo aikštelių ženklinimą.
Ši klasė neapima pirminio grunto pervežimo (žr. 45.11).
45212212 ir DA03,
45230000,
išskyrus:
45231000,
45232000,
45234115
9.
45.24
Vandens statinių statyba
Ši klasė apima:
– statybą:
– vandens kelių, uostų ir upių darbų, poilsinių prieplaukų (valčių prieplaukų), šliuzų ir t. t.,
– užtvankų ir nutekamųjų griovių,
– dugno valymo darbus,
– darbus po vandeniu.
45240000
10.
45.25
Kiti statybos darbai, įskaitant specialiuo-sius profesinius darbus
Ši klasė apima:
– statybos darbus, apimančius vieną konkrečią statybos sritį, kuriems atlikti reikia specialių žinių arba įrangos,
– pamatų įrengimą, įskaitant polių įleidimą,
– vandens šulinių gręžimą ir statybą, šachtų įrengimą,
– ne savos gamybos plieno detalių montavimą,
– plieno lankstymą,
– mūrijimą ir grindimą,
– pastolių ir darbo platformų įrengimą ir išardymą, įskaitant pastolių ir darbo platformų nuomą,
– kaminų ir pramoninių krosnių įrengimą.
Ši klasė neapima pastolių nuomos be jų įrengimo ir išardymo (žr. 71.32).
45250000,
45262000
11.
45.3
Pastatų įrengimas
45300000
12.
45.31
Elektros laidų ir kitokios armatūros įrengimas
Ši klasė apima įrengimą pastatuose ar kituose statiniuose:
– elektros laidų ir armatūros,
– telekomunikacijos sistemų,
– elektrinių šildymo sistemų,
– radijo ir televizijos antenų (gyvenamiesiems namams),
– priešgaisrinės signalizacijos,
– įsilaužimo signalizacijos sistemų,
– liftų ir eskalatorių,
– žaibolaidžių ir t. t.
45213316,
45310000,
išskyrus
45316000
13.
45.32
Veikla, susijusi su izoliacijos darbais
Ši klasė apima šiluminės, garso arba vibracijos izoliacijos įrengimą pastatuose arba kituose statiniuose.
Ši klasė neapima sandarinimo darbų (žr. 45.22).
45320000
14.
45.33
Santechnikos darbai
Ši klasė apima šiuos darbus pastatuose arba kituose statiniuose:
– santechnikos ir sanitarijos įrangos montavimą,
– dujotiekio armatūros įrengimą,
– šildymo, vėdinimo, šaldymo ar kondicionavimo įrangos ir kanalų įrengimą,
– automatinių gesinimo sistemų įrengimą.
Ši klasė neapima elektrinių šildymo sistemų įrengimo (žr. 45.31).
45330000
15.
45.34
Kiti pastatų įrengimo darbai
Ši klasė apima:
– kelių, geležinkelių, oro ir jūrų uostų apšvietimo ir signalų sistemų įrengimą,
– armatūros ir armatūros reikmenų pastatuose ir kituose statiniuose įrengimą (niekur kitur nepriskirta).
45234115,
45316000,
45340000
16.
45.4
Pastatų apdaila
45400000
17.
45.41
Tinkavimas
Ši klasė apima vidaus ir išorės tinkavimo ar gipso klojimo darbus pastatuose ir kituose statiniuose, įskaitant grebėstų medžiagas.
45410000
18.
45.42
Staliaus dirbinių įrengimas
Ši klasė apima:
– ne savos gamybos durų, langų, durų ir langų rėmų, sumontuojamųjų virtuvių, laiptinių, parduotuvių armatūros ir pan. iš medžio arba kitų medžiagų įrengimą,
– vidaus apdailos darbus, pavyzdžiui, lubų, medinių sienų dangos, slankiųjų pertvarų ir t. t. įrengimą.
Ši klasė neapima parketo ir kitokių medinių grindų dangos klojimo (žr. 45.43).
45420000
19.
45.43
Grindų ir sienų dengimas
Ši klasė apima šiuos klojimo, dengimo, kabinimo arba tiesimo darbus pastatuose ar kituose statiniuose:
– keraminių, betoninių arba graviruoto akmens sienų arba grindų plytelių klojimą,
– parketo ir kitokių medinių grindų dangos, kiliminių ir linoleumo grindų dangos klojimą, įskaitant pagamintą iš gumos arba plastiko grindų dangą,
– terrazzo, marmuro, granito arba skalūno grindų dangos klojimą arba sienų dangos įrengimą,
– tapetų klijavimą.
45430000
20.
45.44
Dažymas ir stiklinimas
Ši klasė apima:
– pastatų išorės ir vidaus dažymą,
– civilinės inžinerijos konstrukcijų dažymą,
– stiklų, veidrodžių ir pan. įrengimą.
Ši klasė neapima langų montavimo (žr. 45.42).
45440000
21.
45.45
Kiti statybos apdailos darbai
Ši klasė apima:
– privačių baseinų įrengimą,
– pastatų valymo garais, smėliasraučiu ir panašius pastatų išorės darbus,
– kitus pastatų apdailos ir užbaigimo darbus (niekur kitur nepriskirtus).
Ši klasė neapima pastatų ir kitų statinių vidaus valymo darbų (žr. 74.70).
45212212 ir DA04,
45450000
22.
45.5
Statybos ar griovimo įrenginių nuoma (su operatorių samdymu)
45500000
23.
45.50
Statybos ar griovimo įrenginių nuoma (su operatorių samdymu)
Ši klasė neapima statybos ar griovimo mašinų ir įrenginių nuomos nesamdant operatorių (žr. 71.32).
45500000
Priedo pakeitimai:
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
2 priedas
TEISĖS AKTŲ, PAGAL KURIUOS SUTEIKIAMI ĮGALIOJIMAI NELAIKOMI SPECIALIOSIOMIS ARBA IŠIMTINĖMIS TEISĖMIS, SĄRAŠAS
Specialiosiomis arba išimtinėmis teisėmis, nurodytomis Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųj […]
1. Teisės plėtoti gamtinių dujų sistemas ir gamtinių dujų įrenginius suteikimas Lietuvos Respublikos gamtinių dujų įstatyme nustatyta tvarka.
2. Leidimų plėtoti elektros energijos gamybos pajėgumus išdavimas pagal Lietuvos Respublikos energetikos įstatyme ar Lietuvos Respublikos atsinaujinančių išteklių energet […]
3. Teisės teikti pašto paslaugą suteikimas Lietuvos Respublikos pašto įstatyme nustatyta tvarka. Ši nuostata netaikoma suteikiant įpareigojimą teikti universaliąją pašto  […]
4. Leidimų naudoti angliavandenilių išteklius išdavimas Lietuvos Respublikos žemės gelmių įstatyme nustatyta tvarka.
5. Viešojo paslaugų pirkimo sutarčių, kaip apibrėžta 2007 m. spalio 23 d. Europos Parlamento ir Tarybos Reglamente (EB) Nr. 1370/2007 dėl keleivinio geležinkelių ir kelių […]
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
3 priedas
LIETUVoS RESPUBLIKOS Pirkimų, atliekamų vandentvarkos, energetikos, transporto Ar pašto paslaugų sritIeS PERKANČIŲJŲ SUBJEKTŲ, ĮSTATYMO 27 STRAIPSNIO 5 DALYJE NURODYTŲ EU […]
1. 1994 m. gegužės 30 d. Europos Parlamento ir Tarybos direktyva 94/22/EB dėl leidimų žvalgyti, tirti ir išgauti angliavandenilius išdavimo ir naudojimosi jais sąlygų (OL […]
2. 1997 m. gruodžio 15 d. Europos Parlamento ir Tarybos direktyva 97/67/EB dėl Bendrijos pašto paslaugų vidaus rinkos plėtros bendrųjų taisyklių ir paslaugų kokybės gerin […]
3. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyva 2009/72/EB dėl elektros energijos vidaus rinkos bendrųjų taisyklių, panaikinanti Direktyvą 2003/54/EB (OL  […]
4. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyva 2009/73/EB dėl gamtinių dujų vidaus rinkos bendrųjų taisyklių, panaikinanti Direktyvą 2003/55/EB (OL 2009  […]
5. 2012 m. lapkričio 21 d. Europos Parlamento ir Tarybos direktyva 2012/34/ES, kuria sukuriama bendra Europos geležinkelių erdvė (OL 2009 L 343, p. 32), taikoma perkantie […]
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
4 priedas
SOCIALINĖS IR KITOS SPECIALIOSIOS PASLAUGOS
Eil.
Nr.
Bendrojo viešųjų pirkimų žodyno (BVPŽ) kodas
Aprašymas
1.
75200000-8; 75231200-6; 75231240-8; 79611000-0; 79622000-0 [Namų ūkio pagalbinių darbininkų parūpinimo paslaugos]; 79624000-4 [Slaugos personalo parūpinimo paslaugos] ir  […]
98513000-2–98514000-9 [Namų ūkių darbo jėgos paslaugos, namų ūkių agentūrų darbuotojų paslaugos, namų ūkių raštinės darbuotojų paslaugos, namų ūkių laikinųjų darbuotojų p […]
Sveikatos, socialinės ir susijusios paslaugos
2.
85321000-5 ir 85322000-2; 75000000-6 [Administracinės, gynybos ir socialinės apsaugos paslaugos]; 75121000-0; 75122000-7; 75124000-1; nuo 79995000-5 iki 79995200-7; nuo 8 […]
Administracinės, socialinės, švietimo, sveikatos priežiūros ir kultūros paslaugos
3.
75300000-9
Privalomojo socialinio draudimo paslaugos. Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų,  […]
4.
75310000-2; 75311000-9; 75312000-6; 75313000-3; 75313100-4; 75314000-0; 75320000-5; 75330000-8; 75340000-1
Išmokų paslaugos
5.
98000000-3; 98120000-0; 98132000-7; 98133110-8 ir 98130000-3
Kitos bendruomenės, socialinės ir asmeninės aptarnavimo paslaugos, įskaitant profesinių organizacijų, politinių organizacijų, jaunimo asociacijų ir kitų narystės organiza […]
6.
98131000-0
Religinės paslaugos
7.
55100000-1–55410000-7; 55521000-8–55521200-0 [55521000-8 Pagaminto valgio tiekimo privatiems namų ūkiams paslaugos, 55521100-9 Skubaus valgių pristatymo į namus paslaugos […]
Viešbučių ir restoranų paslaugos
8.
79100000-5–79140000-7;
75231100-5
Teisinės paslaugos, išskyrus tas, kurios nepatenka į taikymo sritį pagal Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų  […]
9.
75100000-7–75120000-3; 75123000-4;
75125000-8–75131000-3
Kitos administracinės ir valdžios paslaugos
10.
75200000-8–75231000-4
Paslaugų teikimas bendruomenei
11.
75231210-9–75231230-5; 75240000-0–75252000-7; 794300000-7; 98113100-9
Kalėjimų paslaugos, visuomenės saugumo ir gelbėjimo paslaugos, išskyrus tas, kurios nepatenka į taikymo sritį pagal Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, […]
12.
79700000-1–79721000-4 [Tyrimo ir apsaugos paslaugos, apsaugos paslaugos, signalizacijos sistemų stebėsenos paslaugos, stebėjimo paslaugos, suradimo sistemų paslaugos, pas […]
79723000-8 [Atliekų analizės paslaugos]
Tyrimo ir apsaugos paslaugos
13.
98900000-2 [Ekstrateritorinių organizacijų ir įstaigų paslaugos] ir 98910000-5 [Specifinės tarptautinių organizacijų ir institucijų paslaugos]
Tarptautinės paslaugos
14.
64000000-6 [Pašto ir telekomunikacijų paslaugos]; 64100000-7 [Pašto ir kurjerių paslaugos];
64110000-0 [Pašto paslaugos]; 64111000-7 [Pašto paslaugos, susijusios su laikraščiais ir periodiniais leidiniais]; 64112000-4 [Pašto paslaugos, susijusios su laiškais]; 6 […]
Pašto paslaugos
15.
50116510-9 [Padangų restauravimo paslaugos]; 71550000-8 [Kalvystės paslaugos]
Įvairios paslaugos
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
5 priedas
KVIETIMO PATEIKTI PASIŪLYMĄ, DALYVAUTI DIALOGE, DALYVAUTI DERYBOSE IR KVIETIMO PATVIRTINTI SUSIDOMĖJIMĄ TURINYS
1. Kvietime pateikti pasiūlymą, dalyvauti dialoge ar dalyvauti derybose perkantysis subjektas pateikia šią informaciją:
1) interneto adresą, kuriuo Centrinėje viešųjų pirkimų informacinėje sistemoje ar kitur paskelbti pirkimo dokumentai;
2) prideda pirkimo dokumentus, jeigu jie dėl šio įstatymo 32 straipsnio 5 dalyje ar 34 straipsnio 5 dalyje nurodytų priežasčių neskelbiami Centrinėje viešųjų pirkimų info […]
3) nuorodą į paskelbtą skelbimą apie pirkimą, skelbimą apie kvalifikacijos vertinimo sistemą, kuriuo kviečiama dalyvauti pirkime;
4) jeigu taikoma, perkančiojo subjekto pateiktos konfidencialios informacijos apsaugos reikalavimus pagal šio įstatymo 32 straipsnio 5 dalį;
5) kai kviečiama pateikti pasiūlymus, – pasiūlymo pateikimo termino pabaigą, adresą ir kalbą (kalbas), kuria (kuriomis) turi būti parengtas pasiūlymas, o kai kviečiama da […]
6) jeigu reikia, nurodo, kokius papildomus dokumentus, patvirtinančius atitiktį nustatytiems reikalavimams dėl pašalinimo pagrindų ir kvalifikacijos, turi pateikti tiekėj […]
7) pasiūlymų vertinimo kriterijų lyginamuosius svorius ir, jeigu reikia, – šių kriterijų reikšmingumą mažėjimo tvarka, jeigu atitinkama informacija nebuvo pateikta skelbi […]
Papunkčio pakeitimai:
8) kitą, perkančiojo subjekto nuomone, reikalingą informaciją.
2. Kvietime patvirtinti susidomėjimą perkantysis subjektas pateikia šią informaciją:
1) interneto adresą, kuriuo Centrinėje viešųjų pirkimų informacinėje sistemoje ar kitur paskelbti pirkimo dokumentai;
2) prideda pirkimo dokumentus, jeigu jie dėl šio įstatymo 32 straipsnio 5 dalyje ar 34 straipsnio 5 dalyje nurodytų priežasčių neskelbiami Centrinėje viešųjų pirkimų info […]
3) jeigu taikytina, perkančiojo subjekto pateiktos konfidencialios informacijos apsaugos reikalavimus pagal šio įstatymo 32 straipsnio 5 dalį;
4) adresą, galutinę datą ir kalbą (kalbas), kuria (kuriomis) galima kreiptis norint gauti likusius pirkimo dokumentus, kurie dar nebuvo pateikti;
5) perkamo objekto pobūdžio ir apimties aprašymą, įskaitant galimybes sudaryti papildomas sutartis, jų sudarymo laiką (jeigu įmanoma jį nurodyti), numatomas skelbimų dėl  […]
6) kad pirkimo būdas yra ribotas konkursas arba skelbiamos derybos;
7) jeigu įmanoma, – datas, kada turi būti pradedamas ir baigiamas prekių tiekimas, paslaugų teikimas, darbų atlikimas;
8) perkančiojo subjekto, kuris sudaro pirkimo sutartį, adresą;
9) apie ekonomines ir technines sąlygas, finansines garantijas ir informaciją, kurios reikalaujama iš tiekėjo;
10) apie sutarties, kurią ketinama sudaryti, rūšį: pirkimas, finansinė nuoma (lizingas), nuoma, pirkimas išsimokėtinai ar šių būdų derinys;
11) pasiūlymų vertinimo kriterijus ir jų lyginamuosius svorius ar, jeigu reikia, – šių kriterijų išdėstymą pagal svarbą, jeigu atitinkama informacija nebuvo pateikta regu […]
12) kitą, perkančiojo subjekto nuomone, reikalingą informaciją.
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
6 priedas
PASIŪLYMŲ, PARAIŠKŲ, PROJEKTO KONKURSŲ PLANŲ IR PROJEKTŲ ELEKTRONINĖMS GAVIMO PRIEMONĖMS IR PRIETAISAMS KELIAMI REIKALAVIMAI
Pasiūlymų, paraiškų, projekto konkursų planų ir projektų elektroninės gavimo priemonės ir prietaisai, naudojant technines priemones ir laikantis atitinkamų procedūrų, tur […]
1. Būtų galima nustatyti tikslų pasiūlymų, paraiškų, planų ir projektų pateikimo laiką ir datą.
2. Būtų tinkamai užtikrinta, kad iki nustatyto termino pabaigos niekas negalėtų susipažinti su duomenimis, perduotais pagal šiuos reikalavimus.
3. Tik valstybės informacinės sistemos tvarkytojo ar analogiškas funkcijas atliekančio asmens, jeigu naudojama ne valstybės informacinė sistema, įgalioti asmenys (toliau  […]
4. Skirtingais pirkimo procedūros arba projekto konkurso etapais prieiga prie visų pateiktų duomenų arba jų dalies būtų įmanoma tik įgaliotiems asmenims.
5. Tik įgalioti asmenys galėtų suteikti prieigą prie perduotų duomenų, kuri būtų galima tik po nustatyto termino.
6. Laikantis šių reikalavimų gauti ir peržiūrėti duomenys ir toliau būtų prieinami tik tiems asmenims, kurie yra įgalioti susipažinti su tokiais duomenimis.
7. Būtų galima tiksliai nustatyti draudimo susipažinti su duomenimis ir šio priedo 2–6 punktuose nurodytų reikalavimų pažeidimus ar bandymus padaryti tokius pažeidimus.
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto
paslaugų srities perkančiųjų subjektų,
įstatymo
7 priedas
LIETUVoS RESPUBLIKOS Pirkimų, atliekamų vandentvarkos, energetikos, transporto Ar pašto paslaugų sritIeS PERKANČIŲJŲ SUBJEKTŲ, ĮSTATYMO 29 STRAIPSNIO 2 DALIES 2 PUNKTE NU […]
1. Tarptautinės darbo organizacijos 1930 m. birželio 10 d. konvencija Nr. 29 dėl priverstinio ar privalomojo darbo.
2. Tarptautinės darbo organizacijos 1948 m. birželio 17 d. konvencija Nr. 87 dėl asociacijų laisvės ir teisės jungtis į organizacijas gynimo.
3. Tarptautinės darbo organizacijos 1949 m. liepos 1 d. konvencija Nr. 98 dėl teisės jungtis į organizacijas ir vesti kolektyvines derybas principų taikymo.
4. Tarptautinės darbo organizacijos 1951 m. birželio 29 d. konvencija Nr. 100 dėl vienodo atlyginimo vyrams ir moterims už lygiavertį darbą.
5. Tarptautinės darbo organizacijos 1957 m. birželio 25 d. konvencija Nr. 105 dėl priverstinio darbo panaikinimo.
6. Tarptautinės darbo organizacijos 1958 m. birželio 25 d. konvencija Nr. 111 dėl diskriminacijos darbo ir profesinės veiklos srityje.
7. Tarptautinės darbo organizacijos 1973 m. birželio 26 d. konvencija Nr. 138 dėl minimalaus įdarbinimo amžiaus.
8. 1985 m. kovo 22 d. Vienos konvencija dėl ozono sluoksnio apsaugos ir jos 1987 m. rugsėjo 16 d. Monrealio protokolas dėl ozono sluoksnį ardančių medžiagų.
9. 1989 m. kovo 22 d. Bazelio konvencija dėl pavojingų atliekų tarpvalstybinių pervežimų bei jų tvarkymo kontrolės (Bazelio konvencija).
10. 1998 m. rugsėjo 10 d. Roterdamo konvencija dėl sutikimo, apie kurį pranešama iš anksto, procedūros, taikomos tam tikroms pavojingoms cheminėms medžiagoms ir pesticida […]
11. Tarptautinės darbo organizacijos 1999 m. birželio 17 d. konvencija Nr. 182 dėl nepriimtino vaikų darbo uždraudimo ir neatidėliotinų veiksmų tokiam darbui panaikinti.
12. 2001 m. gegužės 22 d. Stokholmo konvencija dėl patvariųjų organinių teršalų (Stokholmo POT konvencija).
Lietuvos Respublikos
pirkimų, atliekamų vandentvarkos,
energetikos, transporto ar pašto paslaugų srities
perkančiųjų subjektų, įstatymo
8 priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1992 m. vasario 25 d. Tarybos direktyva 92/13/EEB dėl įstatymų ir kitų teisės aktų, reglamentuojančių Bendrijos taisyklių taikymą viešųjų pirkimų tvarkai vandens, ener […]
2. 2002 m. lapkričio 5 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 2195/2002 dėl bendro viešųjų pirkimų žodyno (BVPŽ) su paskutiniais pakeitimais, padarytais 20 […]
3. 2003 m. gegužės 26 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1059/2003 dėl bendro teritorinių statistinių vienetų klasifikatoriaus (NUTS) nustatymo su pask […]
4. 2009 m. balandžio 23 d. Europos Parlamento ir Tarybos direktyva 2009/33/EB dėl skatinimo naudoti netaršias ir efektyviai energiją vartojančias kelių transporto priemon […]
5. 2014 m. vasario 26 d. Europos Parlamento ir Tarybos direktyva 2014/25/ES dėl subjektų, vykdančių veiklą vandens, energetikos, transporto ir pašto paslaugų sektoriuose, […]
6. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos direktyva 2014/55/ES dėl elektroninių sąskaitų faktūrų naudojimo viešuosiuose pirkimuose.
7. 2023 m. rugsėjo 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2023/1791 dėl energijos vartojimo efektyvumo, kuria iš dalies keičiamas Reglamentas (ES) 2023/955.
_______________
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 19 straipsnio pakeiti […]
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 39, 48, 50, 95 ir 100 […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 48 straipsnio pakeiti […]
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 2, 29, 31, 34, 37, 39 […]
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 2, 29, 37, 39, 48, 50 […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 35 straipsnio pakeiti […]
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 2, 29, 31, 34, 37, 39 […]
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 68 ir 104 straipsnių  […]
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 12, 13 ir 94 straipsn […]
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 37 ir 68 straipsnių p […]
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 2, 29, 50 ir 95 strai […]
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 58 straipsnio pakeiti […]
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 8 priedo pakeitimo įs […]
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 16 ir 101 straipsnių  […]
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo Nr. XIII-328 2 straipsnio pakeitim […]

### x0b4b8ca21ca
Tool says: a time limit has passed.
Details: terminas 2017-04-18 ankstesnis už priėmimo datą 2017-05-02 | limit: 2017-04-18, adopted: 2017-05-02
Adopted / register number of the citing law: Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas

---

## LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Įstatymo įsigaliojimas ir įgyvendinimas
1. Šis įstatymas, išskyrus 3 straipsnį, įsigalioja 2019 m. sausio 1 d.
2. Pareigūnai, kurie iki šio įstatymo įsigaliojimo ėjo pareigas teisingumo ir finansų ministrų valdymo sričių statutinėse įstaigose, laikomi vidaus tarnybos sistemos pare […]
3. Iki šio įstatymo įsigaliojimo į pakaitinio pareigūno pareigas teisingumo ministro ar finansų ministro valdymo sričių statutinėse įstaigose priimti asmenys šias pareiga […]
4. Įsigaliojus šiam įstatymui pareigūnams, tarnaujantiems vidaus reikalų ministro valdymo srities statutinėse įstaigose, ir toliau taikomos Lietuvos Respublikos vidaus ta […]
5. Teisingumo ministro valdymo srities statutinių įstaigų pareigūnų tarnybiniai rangai, kuriuos pareigūnai turėjo iki šio įstatymo įsigaliojimo, prilyginami pareigūnų nek […]
1) pataisos generalinio pareigūno rangas – vidaus tarnybos generolo laipsniu;
2) pataisos vyriausiojo pareigūno rangas – vidaus tarnybos pulkininko laipsniu;
3) pataisos vyresniojo pareigūno I rangas – vidaus tarnybos pulkininko leitenanto laipsniu;
4) pataisos vyresniojo pareigūno II rangas – vidaus tarnybos majoro laipsniu;
5) pataisos vyresniojo pareigūno III rangas – vidaus tarnybos kapitono laipsniu;
6) pataisos pareigūno I rangas – vidaus tarnybos vyresniojo leitenanto laipsniu;
7) pataisos pareigūno II rangas – vidaus tarnybos leitenanto laipsniu;
8) pataisos pareigūno III rangas – vidaus tarnybos vyresniojo puskarininkio laipsniu;
9) pataisos jaunesniojo pareigūno I rangas – vidaus tarnybos puskarininkio laipsniu;
10) pataisos jaunesniojo pareigūno II rangas – vidaus tarnybos jaunesniojo puskarininkio laipsniu;
11) pataisos jaunesniojo pareigūno III rangas – vidaus tarnybos jaunesniojo puskarininkio laipsniu.
6. Finansų ministro valdymo srities statutinių įstaigų pareigūnų pareiginiai laipsniai, kuriuos pareigūnai turėjo iki šio įstatymo įsigaliojimo, prilyginami pareigūnų nek […]
1) vyriausiojo valstybės muitininko pareiginis laipsnis – vidaus tarnybos generolo laipsniu;
2) vyresniojo muitininko pareiginis laipsnis – vidaus tarnybos pulkininko laipsniu;
3) I rango muitininko pareiginis laipsnis – vidaus tarnybos pulkininko leitenanto laipsniu;
4) II rango muitininko pareiginis laipsnis – vidaus tarnybos majoro laipsniu;
5) III rango muitininko pareiginis laipsnis – vidaus tarnybos kapitono laipsniu;
6) I klasės muitininko pareiginis laipsnis – vidaus tarnybos vyresniojo leitenanto laipsniu;
7) II klasės muitininko pareiginis laipsnis – vidaus tarnybos leitenanto laipsniu;
8) III klasės muitininko pareiginis laipsnis – vidaus tarnybos vyresniojo puskarininkio laipsniu.
7. Iki šio įstatymo įsigaliojimo vidaus reikalų ministro valdymo srities pareigūnams suteikti laipsniai, taip pat vadovaujantis šio straipsnio 5 ir 6 dalimis pervardyti l […]
8. Jeigu iki šio įstatymo įsigaliojimo vidaus reikalų ministro valdymo srities pareigūnui suteiktas laipsnis, taip pat vadovaujantis šio straipsnio 5 ar 6 dalimi pervardy […]
9. Teisingumo ir finansų ministrų valdymo sričių centrinių statutinių įstaigų vadovai, iki šio įstatymo įsigaliojimo paskirti į pareigas nustatytai kadencijai (laikotarpi […]
10. Iki šio įstatymo įsigaliojimo į pareigas neterminuotai paskirti teisingumo ir finansų ministrų valdymo sričių centrinių statutinių įstaigų vadovų pavaduotojai toliau  […]
11. Teisingumo ir finansų ministrų valdymo sričių statutinių įstaigų vadovai, iki šio įstatymo įsigaliojimo paskirti į pareigas nustatytai kadencijai (laikotarpiui), šias […]
12. Iki šio įstatymo įsigaliojimo neterminuotai paskirti į pareigas teisingumo ir finansų ministrų valdymo sričių statutinių įstaigų vadovų pavaduotojai toliau eina parei […]
13. Jeigu iki šio įstatymo 1 straipsnyje išdėstyto Lietuvos Respublikos vidaus tarnybos statuto įsigaliojimo vidaus reikalų ir teisingumo ministrų valdymo sričių statutin […]
14. Jeigu iki šio įstatymo 1 straipsnyje išdėstyto Lietuvos Respublikos vidaus tarnybos statuto įsigaliojimo finansų ministro valdymo srities statutinėse įstaigose pareig […]
15. Teisingumo ir finansų ministrų valdymo sričių statutinių įstaigų pareigūnai, kurie neturi einamoms pareigoms būtino išsilavinimo, jį privalo įgyti per 5 metus nuo šio […]
16. Per šio straipsnio 15 dalyje nurodytą laiką būtino išsilavinimo neįgiję pareigūnai, jeigu nėra galimybės jų sutikimu juos perkelti į kitas lygiavertes pareigūno parei […]
17. Šio straipsnio 15 ir 16 dalių nuostatos netaikomos pareigūnams, kuriems iki teisės gauti visą senatvės pensiją atsiradimo liko ne daugiau negu 5 metai.
18. Nepanaudotos kasmetinės atostogos, kurios pareigūnui priklausė iki šio įstatymo įsigaliojimo, suteikiamos pagal iki šio įstatymo įsigaliojimo galiojusius teisės aktus […]
>>> 19. Teisingumo ministro valdymo srities statutinių įstaigų pareigūnai, į tarnybą Kalėjimų departamente prie Lietuvos Respublikos teisingumo ministerijos ir jam pavaldžiose įstaigose priimti iki šio įstatymo įsigaliojimo, gali tarnauti tol, kol jiems sukaks 55 metai, priimti iki 2015 m. kovo 1 d., – kol jiems sukaks 50 metų.
20. Finansų ministro valdymo srities statutinių įstaigų pareigūnai, į tarnybą muitinėje priimti iki šio įstatymo įsigaliojimo, gali tarnauti:
1) muitinės pareigūnai, išskyrus šios dalies 2 punkte nurodytus pareigūnus, – kol jiems sukaks 65 metai;
2) muitinės mobiliųjų grupių pareigūnai, muitinės postų pareigūnai ir muitinės pareigūnai, atliekantys kriminalinę žvalgybą ir (arba) ikiteisminį tyrimą, – kol jiems suka […]
21. Teisingumo ir finansų ministrų valdymo sričių statutinių įstaigų pareigūnai, kuriems iki šio įstatymo įsigaliojimo buvo pratęsta tarnyba ir kurių amžius įsigaliojus š […]
22. Šio straipsnio 19, 20 ir 21 dalyse nurodytiems pareigūnams jų rašytiniu prašymu, pateiktu per vienus metus nuo šio įstatymo įsigaliojimo dienos, taikoma šio įstatymo  […]
23. Šio straipsnio 19, 20 ir 21 dalyse nurodytiems pareigūnams ir iki šio įstatymo įsigaliojimo atleistiems teisingumo ir finansų ministrų valdymo sričių statutinių įstai […]
24. Finansų ministro valdymo srities statutinių įstaigų pareigūnai, kurių sveikata juos priimant į tarnybą nebuvo patikrinta Centrinėje medicinos ekspertizės komisijoje,  […]
25. Finansų ir teisingumo ministrų valdymo sričių statutinių įstaigų pareigūnai iki šio įstatymo įsigaliojimo išduotas tarnybines uniformas su skiriamaisiais ženklais dėv […]
26. Iki šio įstatymo įsigaliojimo pradėtos tarnybinių nuobaudų skyrimo procedūros turi būti tęsiamos, kol bus baigtos, iki šio įstatymo įsigaliojimo galiojusia tvarka.
27. Pareigūnams, iki šio įstatymo įsigaliojimo perkeltiems į karjeros valstybės tarnautojo pareigas Lietuvos Respublikos vidaus reikalų ministerijoje arba nusiųstiems eit […]
28. Šio straipsnio 27 dalyje nurodyti pareigūnai, nustoję eiti karjeros valstybės tarnautojo pareigas, grąžinami į iki įtraukimo į Vidaus reikalų ministerijos kadrų rezer […]
29. Šio įstatymo 1 straipsnyje išdėstyto Lietuvos Respublikos vidaus tarnybos statuto 43 ir 44 straipsnių nuostatos taikomos tik materialinei žalai, atsiradusiai dėl veik […]

### x7d44e7733aa
Tool says: a time limit has passed.
Details: terminas 2015-03-01 ankstesnis už priėmimo datą 2018-06-29 | limit: 2015-03-01, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS
Citing article, whole:
55 straipsnis. Vidaus tarnybos stažas
>>> 1. Pareigūno vidaus tarnybos stažas skaičiuojamas tarnybos pradžia laikant jo priėmimo į vidaus tarnybą datą ir į vidaus tarnybos stažą papildomai įskaitant (tarp jų ir laikotarpius, buvusius iki 1990 m. kovo 11 d.):
1) faktinį tarnybos vidaus reikalų, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Specialiųjų tyrimų tarnyboje, Kalėjimų departamente, jam pavaldžiose įstaigose ir valstybės įmonėse ir Lietuvos Respublikos muitinėje laiką nuo paskyrimo į pareigūno pareigas ar kario statuso įgijimo dienos;
2) darbo įstaigose ir organizacijose laiką, jeigu pareigūnas buvo nusiųstas dirbti į jas būdamas įtrauktas į Vidaus reikalų ministerijos, Lietuvos Respublikos valstybės saugumo departamento ar Lietuvos Respublikos krašto apsaugos ministerijos kadrų rezervą ar Specialiųjų tyrimų tarnybos personalo rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laiką, jeigu vėliau jis išteisintas;
4) faktinį tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laiką – Vyriausybės nustatyta tvarka;
5) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose, Kalėjimų departamente ir jam pavaldžiose įstaigose ir valstybės įmonėse laiką Darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno pareigoms;
6) darbo laiką, dirbtą profesionaliosios priešgaisrinės apsaugos padalinio vadovu, operatyviniu budėtoju, profilaktikos instruktoriumi, sargybos viršininku, skyrininku, ugniagesiu (gaisrininku), vairuotoju, dispečeriu, dujų ir dūmų apsaugos tarnybos meistru (priešdūminės ir priešdujinės tarnybos meistru) Darbo sutarties įstatymo pagrindais, jeigu vėliau šis darbuotojas buvo paskirtas statutiniu priešgaisrinės apsaugos pareigūnu;
>>> 7) vieną tarnybos ar darbo dieną Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – kaip tris tarnybos dienas;
>>> 8) pareigūnui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmeniui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
9) mokymosi statutinėse profesinio mokymo įstaigose, aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laiką. Mokymosi tokiose pat kitų valstybių mokyklose laikas gali būti įskaitytas į vidaus tarnybos stažą Vyriausybės nustatyta tvarka. Į vidaus tarnybos stažą taip pat įskaitoma pusė mokymosi kitose aukštosiose mokyklose laiko, jeigu jas baigę asmenys per 3 mėnesius raštu pareiškė valią stoti į vidaus tarnybą, pailginant šį 3 mėnesių laikotarpį ligos, nėštumo ir gimdymo bei tėvystės atostogų, taip pat būtinosios tarnybos kariuomenėje ar dalyvavimo kariniuose mokymuose trukme;
10) pareigūno laikinojo nedarbingumo laiką, kasmetinių, papildomų, nėštumo ir gimdymo, tėvystės, vaiko priežiūros, mokymosi, persikėlimo ir nemokamų atostogų laiką, priverstinės pravaikštos dėl neteisėto atleidimo iš pareigų laiką, taip pat buvimo Vidaus reikalų ministerijos personalo žinioje laiką;
11) vieną tarnybos dieną tarptautinių organizacijų misijose Vyriausybės siuntimu taikos įvedimo misijose – kaip 3 dienas, taikos palaikymo misijose ir patarėjų bei stebėtojų misijose – kaip 2 dienas.
2. Priedo už tarnybos Lietuvos valstybei stažą dydis yra 1 procentas pareiginės algos už kiekvienus metus, įskaičiuojamus į pagal šio straipsnio 1 dalyje nustatytą vidaus tarnybos stažą, į jį papildomai įskaitant Valstybės tarnybos įstatyme nustatytą valstybės tarnautojo tarnybos stažą. Priedas už tarnybos Lietuvos valstybei stažą negali viršyti 30 procentų pareiginės algos.

### x4bbc38eda6f
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2018-06-29 | limit: 1990-03-11, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x682c284f785
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2018-06-29 | limit: 1991-08-23, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x5b42c3ac465
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2018-06-29 | limit: 1991-08-23, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x9055ed8803d
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2018-06-29 | limit: 1991-08-23, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x96ffaace512
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2018-06-29 | limit: 1991-12-31, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xf3a67f3cb47
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2018-06-29 | limit: 1991-12-02, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x8d58033aae2
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2018-06-29 | limit: 1991-12-31, adopted: 2018-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas
Citing article, whole:
34 straipsnis. Skundų teikimas
>>> 1. Paslaugos gavėjas ar kitas subjektas, nurodytas Reglamento (ES) 2022/2065 53 straipsnyje, turi teisę Ryšių reguliavimo tarnybai pateikti skundą dėl galimų tarpininkavimo paslaugų teikėjų padarytų Reglamento (ES) 2022/2065 pažeidimų (toliau – skundas). Jei skundo nagrinėjimas priskirtas kitos kompetentingos institucijos kompetencijai, Ryšių reguliavimo tarnyba šį skundą perduoda nagrinėti atitinkamai kompetentingai institucijai. Paslaugos gavėjas taip pat turi teisę pateikti skundą tiesiogiai Valstybinei vartotojų teisių apsaugos tarnybai, Valstybinei duomenų apsaugos inspekcijai, Žurnalistų etikos inspektoriaus tarnybai dėl galimų tarpininkavimo paslaugų teikėjų padarytų Reglamento (ES) 2022/2065 pažeidimų, priskirtų šių institucijų kompetencijai. Skundą išnagrinėjusios Valstybinė vartotojų teisių apsaugos tarnyba, Valstybinė duomenų apsaugos inspekcija, Žurnalistų etikos inspektoriaus tarnyba ne vėliau kaip per 5 darbo dienas informuoja Ryšių reguliavimo tarnybą apie gautą skundą ir dėl jo priimtą sprendimą. Jei gautame skunde nurodytos aplinkybės ar jų dalis nepatenka į Valstybinės vartotojų teisių apsaugos tarnybos, Valstybinės duomenų apsaugos inspekcijos, Žurnalistų etikos inspektoriaus tarnybos kompetenciją, skundas ar jo dalis kartu su visais reikalingais dokumentais yra perduodamas kitai kompetentingai institucijai. Jei skunde dėl galimo Reglamento (ES) 2022/2065 pažeidimo nurodytos aplinkybės patenka į kitos Europos Sąjungos valstybės narės kompetencijos sritį, kompetentingos institucijos perduoda skundą ar jo dalį įsisteigimo valstybės narės skaitmeninių paslaugų koordinatoriui. Kompetentingos institucijos apie skundo perdavimą informuoja paslaugos gavėją ir Ryšių reguliavimo tarnybą, jei skundą ar jo dalį perdavusi kompetentinga institucija nėra pati Ryšių reguliavimo tarnyba. Kompetentingų institucijų skundų perdavimo ir informavimo terminai nustatomi Lietuvos Respublikos viešojo administravimo įstatymo 11 straipsnio 4 dalyje.
2. Rašytinį skundą galima pateikti elektroninėmis priemonėmis, atsiųsti paštu arba pateikti tiesiogiai, atvykus į kompetentingą instituciją. Elektroninėmis priemonėmis pateiktas skundas turi būti pasirašytas kvalifikuotu elektroniniu parašu arba suformuotas elektroninėmis priemonėmis, kuriomis užtikrinamas teksto vientisumas ir nepakeičiamumas.
3. Skunde turi būti nurodoma:
1) kompetentinga institucija, į kurią kreipiamasi;
2) skundo surašymo data ir paslaugos gavėjo, pateikusio skundą, parašas;
3) paslaugos gavėjo vardas, pavardė (jei kreipiasi fizinis asmuo) arba pavadinimas, kodas (jei kreipiasi juridinis asmuo, kita organizacija ar jų padalinys) ir kontaktiniai duomenys;
4) skundžiamo tarpininkavimo paslaugų teikėjo – juridinio asmens, kitos organizacijos ar jų padalinio – pavadinimas ir kodas arba tarpininkavimo paslaugų teikėjo – fizinio asmens – vardas ir pavardė, kontaktiniai duomenys, jei jie žinomi;
5) skundžiamų veiksmų aprašymas, įskaitant faktines aplinkybes dėl tarpininkavimo paslaugų teikėjo pažeidimo ar neveikimo;
6) paskyros pavadinimas ir (ar) universalusis ištekliaus adresas (URL), kuriuose yra su skundu susijusi informacija, jei tokia informacija turima;
7) paslaugos gavėjo prašymas kompetentingai institucijai.
4. Kartu su skundu pateikiami visi dokumentai, reikalingi skundui nagrinėti.
5. Jei skundą teikia paslaugos gavėjo atstovas, jis taip pat nurodo savo duomenis pagal šio straipsnio 3 dalies 3 punktą, pateikia skundą pasirašiusio atstovo įgaliojimą, kuriuo patvirtinamas atstovavimo pagrindas.

### 3f1ee56d793e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
18 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 38 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 38 straipsnio 1 dalį ir ją išdėstyti taip:
>>> ¶2 „1. Teisę gauti našlaičių pensiją turi mirusiojo (paskelbto mirusiu) vaikai ir įvaikiai iki 18 metų, taip pat vyresni, jeigu jie nedarbingais ar iš dalies darbingais (iki 2005 m. liepos 1 d. – invalidais) pripažinti iki dienos (įskaitytinai), kurią jiems sukanka 24 metai, taip pat tie, kurie dėl ligos ar traumos, atsiradusios, iki jiems sukako 24 metai, padarinių nedarbingais ar iš dalies darbingais (iki 2005 m. liepos 1 d. – invalidais) pripažinti po 24 metų sukakties dienos, tačiau ne vėliau kaip iki dienos (įskaitytinai), kurią jiems sukanka 26 metai, ir jeigu jie nuo pripažinimo nedarbingais ar iš dalies darbingais (invalidais) dienos nuolat yra nedarbingi ar iš dalies darbingi (invalidai).“

### x0be3ea68b21
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2005-07-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x1d5509a17a1
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2005-07-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
9^2 straipsnis. Asmens sveikatos priežiūros paslaugų įrašymo į Privalomojo sveikatos draudimo fondo biudžeto lėšomis apmokamų asmens sveikatos priežiūros paslaugų sąrašą ir išbraukimo iš šio sąrašo sąlygos ir tvarka
1. Į Privalomojo sveikatos draudimo fondo biudžeto lėšomis apmokamų asmens sveikatos priežiūros paslaugų sąrašą (toliau šiame straipsnyje – Sąrašas) įrašytinų ar iš jo br […]
2. Komitetas atlieka vertinimą:
1) naujų, neįrašytų į Sąrašą asmens sveikatos priežiūros paslaugų, kurios galėtų būti apmokamos Privalomojo sveikatos draudimo fondo biudžeto lėšomis;
2) įrašytų į Sąrašą asmens sveikatos priežiūros paslaugų, dėl kurių teikimo ir (ar) organizavimo reikalavimų ir (ar) apmokėjimo tvarkos pakeitimų didėja Privalomojo sveik […]
3) dėl įrašytų į Sąrašą asmens sveikatos priežiūros paslaugų išbraukimo iš Sąrašo;
4) asmens sveikatos priežiūros paslaugų, būtinų siekiant paskirti ir (ar) vartoti vaistą ir (ar) naudoti medicinos pagalbos priemonę, kuriuos Farmacijos įstatymo 58 strai […]
3. Siūlymą dėl šio straipsnio 2 dalyje nurodytų paslaugų įrašymo į Sąrašą ar išbraukimo iš jo gali pateikti:
1) Sveikatos apsaugos ministerija;
2) Valstybinė ligonių kasa;
3) universiteto ligoninė;
4) asmens sveikatos priežiūros specialistus vienijanti asociacija;
5) asmens sveikatos priežiūros įstaigas vienijanti asociacija;
6) tik dėl šio straipsnio 2 dalies 4 punkte nurodytų paslaugų – pareiškėjai, turintys teisę pateikti Farmacijos įstatymo 58 straipsnio 2 dalyje nurodytą paraišką.
4. Šiame straipsnyje nustatyta tvarka Komitetas nevertina asmens sveikatos priežiūros paslaugų, kai:
1) didinamos asmens sveikatos priežiūros paslaugų, įrašytų į Sąrašą, bazinės kainos ir nekeičiami nei sveikatos apsaugos ministro patvirtinti šių paslaugų teikimo reikala […]
2) dėl krizės ar ekstremaliosios situacijos prireikia Privalomojo sveikatos draudimo fondo biudžeto lėšomis apmokėti naujas, neįrašytas į Sąrašą asmens sveikatos priežiūr […]
3) dėl sveikatos apsaugos ministro patvirtintų asmens sveikatos priežiūros paslaugos teikimo ir (ar) organizavimo reikalavimų pakeitimų nereikia daugiau Privalomojo sveik […]
4) asmens sveikatos priežiūros paslauga kompensuotina Privalomojo sveikatos draudimo fondo biudžeto lėšomis, vadovaujantis Farmacijos įstatymo 59^2 straipsnyje nustatyta  […]
5) siūloma įdiegti naują, neįrašytą į Sąrašą asmens sveikatos priežiūros paslaugą arba atlikti įrašytos į Sąrašą asmens sveikatos priežiūros paslaugos teikimo arba organi […]
5. Šio straipsnio 3 dalyje nurodyti subjektai Komitetui teikia paraiškas dėl šio straipsnio 2 dalyje nurodytų asmens sveikatos priežiūros paslaugų vertinimo. Paraiškos fo […]
6. Komitetas vertina paraiškas, pateiktas iki praėjusių metų gruodžio 31 d. Vertinant šio straipsnio 2 dalies 4 punkte nurodytas asmens sveikatos priežiūros paslaugas, ši […]
1) asmens sveikatos priežiūros paslaugos veiksmingumas yra pagrįstas medicinos mokslo įrodymais;
2) asmens sveikatos priežiūros paslaugos poreikis – daugiau kaip vienas sveikatos sutrikimo atvejis, tenkantis 200 000 Lietuvos Respublikos gyventojų per kalendorinius me […]
3) paslaugai įdiegti ir (ar) plėtoti reikalinga infrastruktūra, sveikatos technologija ar organizavimo modelis buvo finansuojami įgyvendinant valstybės biudžeto, Europos  […]
4) paslaugos įdiegimas ir (ar) plėtojimas numatytas Lietuvos Respublikos įstatymo ar Vyriausybės nutarimo įgyvendinamajame teisės akte;
5) asmens sveikatos priežiūros paslaugos poveikis ligoms ir būklėms, lemiančioms didžiausią šalies gyventojų ligotumą ir mirtingumą, ir (ar) svarbiausiems vertinamiems vi […]
6) paslaugos teikiama sveikatos, socialinė, technologinė ir (ar) racionalaus išteklių naudojimo pridėtinė vertė;
7) paslaugos teikimo metinis poveikis Privalomojo sveikatos draudimo fondo biudžetui;
8) galimybė užtikrinti visuotinį paslaugos prieinamumą.
>>> 7. Šio straipsnio 3 dalyje nurodytų subjektų skundus dėl šio straipsnio 6 dalyje nurodyto Komiteto atlikto vertinimo sveikatos apsaugos ministro nustatyta tvarka nagrinėja sveikatos apsaugos ministro sudaryta nuolatinė Apeliacinė komisija.
8. Sveikatos apsaugos ministras kiekvienais metais iki spalio 1 d. priima sprendimą dėl Komiteto prioriteto tvarka išdėstytų asmens sveikatos priežiūros paslaugų įrašymo  […]
9. Šio straipsnio 6 dalyje nurodytų vertinimo kriterijų aprašą, asmens sveikatos priežiūros paslaugų išdėstymo pagal prioritetą tvarką ir šio straipsnio 8 dalyje nurodyto […]
9^3^ straipsnis. Asmens sveikatos priežiūros paslaugų vertinimo komitetas ir Apeliacinė komisija
1. Komitetas sudaromas iš dviejų Sveikatos apsaugos ministerijos, dviejų Valstybinės ligonių kasos, dviejų Valstybinės akreditavimo sveikatos priežiūros veiklai tarnybos  […]
2. Apeliacinė komisija sudaroma iš dviejų Sveikatos apsaugos ministerijos, dviejų gydytojams ir dviejų pacientams atstovaujančių organizacijų atstovų. Apeliacinės komisij […]
3. Komiteto ir Apeliacinės komisijos nariai, nevykdę šiame įstatyme ir kituose teisės aktuose jiems nustatytų pareigų ar netinkamai jas vykdę, sveikatos apsaugos ministro […]
4. Komiteto ir Apeliacinės komisijos funkcijas ir darbo organizavimo tvarką nustato šis įstatymas ir sveikatos apsaugos ministras.

### d8ddaa3babc6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Dėl Lietuvos Respublikos 1996 metų valstybės biudžeto ir atskaitymų į savivaldybių biudžetus normatyvų bei dotacijų patvirtinimo
Citing article, whole:
8 straipsnis. Nustatyti, kad už skolintus iš Lietuvos banko
>>> ¶1 išteklius, iki 1993 m. vasario 1 d. panaudotus gyvenamiesiems
¶2 namams, butams statyti lengvatinėmis sąlygomis, kredituojantys
¶3 bankai palūkanų Lietuvos bankui nemoka. Už Lietuvos banko
¶4 paskolintus kredito išteklius gyvenamiesiems namams, butams
¶5 statyti lengvatinėmis sąlygomis kredituojantiems bankams
¶6 nustatoma maržos dydžio palūkanų norma, neviršijanti 5 procentų
¶7 metinių palūkanų.
¶8 Nr.1-1271, 96.04.02, Žin., 1996, Nr.33-811 (96.04.12)

### xfc5c87c16f4
Tool says: a time limit has passed.
Details: terminas 1993-02-01 ankstesnis už priėmimo datą 1995-12-07 | limit: 1993-02-01, adopted: 1995-12-07
Adopted / register number of the citing law: Dėl Lietuvos Respublikos 1996 metų valstybės biudžeto ir atskaitymų į savivaldybių biudžetus normatyvų bei dotacijų patvirtinimo

---

## Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymas
Citing article, whole:
49^1 straipsnis. Ypatingos svarbos subjektų nustatymas
1. Ministerija, kuriai vadovaujančio ministro valdymo sričiai priskirtas juridinis asmuo, kita organizacija ar jų padalinys, identifikuoja ypatingos svarbos subjektus atsižvelgdama į Vyriausybės tvirtinamas ypatingos svarbos subjektų atsparumo stiprinimo gaires, nacionalinį galimų pavojų ir ekstremaliųjų situacijų rizikos vertinimą ir visas šias sąlygas:
1) juridinis asmuo, kita organizacija ar jų padalinys teikia vieną ar daugiau būtinųjų paslaugų Lietuvos Respublikoje;
2) juridinis asmuo, kita organizacija ar jų padalinys valdo ypatingos svarbos infrastruktūrą, kuri yra Lietuvos Respublikos teritorijoje;
3) įvykis, ekstremalusis įvykis, ypatingas įvykis, ekstremalioji situacija ar krizė, įvertinus šio straipsnio 2 dalyje nurodytus kriterijus, turi didelį trikdomąjį poveikį vienos ar daugiau būtinųjų paslaugų teikimui arba kitos (-ų) būtinosios (-ųjų) paslaugos (-ų) teikimui šio įstatymo 1 priede nurodytuose sektoriuose, kurie yra priklausomi nuo tos (tų) būtinosios (-ųjų) paslaugos (-ų).
2. Didelis trikdomasis poveikis nustatomas įvertinus šiuos kriterijus, kurie detalizuojami Vyriausybės tvirtinamose ypatingos svarbos subjektų atsparumo stiprinimo gairėse:
1) vartotojų, kurie priklauso nuo juridinio asmens, kitos organizacijos ar jų padalinio teikiamos būtinosios paslaugos, skaičių;
2) šio įstatymo 1 priede nurodytų kitų sektorių ir subsektorių priklausomybę nuo atitinkamos būtinosios paslaugos;
3) poveikį, kurį įvykis, ekstremalusis įvykis, ypatingas įvykis, ekstremalioji situacija ar krizė dėl savo masto ir trukmės galėtų padaryti gyventojų gyvybei ar sveikatai, jų būtiniausioms gyvenimo (veiklos) sąlygoms, turtui, aplinkai, gyvybiškai svarbių valstybės funkcijų atlikimui, viešajai tvarkai;
4) juridinio asmens, kitos organizacijos ar jų padalinio rinkos dalį būtinųjų paslaugų rinkoje;
5) teritoriją, kurioje įvykis, ekstremalusis įvykis, ypatingas įvykis, ekstremalioji situacija ar krizė galėtų daryti poveikį, įskaitant bet kokius tarpvalstybinius padarinius;
6) juridinio asmens, kitos organizacijos ar jų padalinio svarbą pakankamam būtinosios paslaugos lygiui užtikrinti atsižvelgiant į būtinosios paslaugos teikimo alternatyvas.
3. Ministerija, kuriai vadovaujančio ministro valdymo sričiai priskirtas juridinis asmuo, kita organizacija ar jų padalinys, pasiūlo Vyriausybei atitinkamą juridinį asmenį, kitą organizaciją ar jų padalinį įtraukti į Vyriausybės tvirtinamą ypatingos svarbos subjektų sąrašą, kartu apie tai informuodama ir tą juridinį asmenį, kitą organizaciją ar jų padalinį.
4. Vyriausybei priėmus sprendimą dėl juridinio asmens, kitos organizacijos ar jų padalinio įtraukimo į ypatingos svarbos subjektų sąrašą ar išbraukimo iš jo, Nacionalinis krizių valdymo centras:
1) ne vėliau kaip per 5 darbo dienas nuo juridinio asmens, kitos organizacijos ar jų padalinio įtraukimo į ypatingos svarbos subjektų sąrašą ar išbraukimo iš jo dienos apie tai informuoja:
a) Lietuvos Respublikos kibernetinio saugumo įstatyme numatytą kompetentingą instituciją, kartu pranešdamas apie ypatingos svarbos subjektus, kurie priskirti šio įstatymo 1 priede nurodytiems bankininkystės, finansų rinkų infrastruktūros ir skaitmeninės infrastruktūros sektoriams, ir jiems taikomas šio įstatymo išimtis;
>>> b) ypatingos svarbos subjektą apie jam taikomus (išbraukimo iš ypatingos svarbos subjektų sąrašo atveju – nebetaikomus) šio įstatymo [[49^2 straipsnyje]] nustatytus reikalavimus ir datą, nuo kurios šie reikalavimai taikomi (nebetaikomi), o ypatingos svarbos subjektą, kuris priskirtas šio įstatymo 1 priede nurodytam bankininkystės, finansų rinkų infrastruktūros ar skaitmeninės infrastruktūros sektoriui, – apie jam taikomas šio įstatymo išimtis;
2) nedelsdamas, bet ne vėliau kaip per 5 darbo dienas nuo juridinio asmens, kitos organizacijos ar jų padalinio įtraukimo į ypatingos svarbos subjektų sąrašą dienos, Europos Komisijai pateikia šią informaciją:
a) papildomų būtinųjų paslaugų, negu nurodytos 2023 m. liepos 25 d. Komisijos reglamente (ES) 2023/2450, kuriuo papildoma Europos Parlamento ir Tarybos direktyva (ES) 2022/2557, nustatant esminių paslaugų sąrašą, Lietuvos Respublikoje sąrašą;
b) ypatingos svarbos subjektų, teikiančių būtinąsias paslaugas ir atitinkančių šio įstatymo 1 priede nurodytą tam tikrą sektorių ir subsektorių, skaičių.
5. Ypatingos svarbos subjektų sąrašas sudaromas, taip pat ne rečiau kaip kas ketverius metus peržiūrimas ir atnaujinamas Vyriausybės tvirtinamose ypatingos svarbos subjektų atsparumo stiprinimo gairėse nustatyta tvarka.
6. Nacionalinį saugumą užtikrinančios institucijos, teisėsaugos institucijos ir teismai ypatingos svarbos subjektams nepriskiriami.

### 286c994681e9
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 49^1 str. 4 d. 1 p. siunčia į 49^2 str., o 49^2 str. 1 d. 1 p. ( krizių valdymo ir civilinės saugos įstatymas) siunčia atgal į 49^1 str. 4 d. 1 p.
Reference: „49^2 straipsnyje“ at 49^1 str. 4 d. 1 p.
The other provision (49^2 str. 1 d. 1 p.): 1) šio įstatymo 49^1 straipsnio 4 dalies 1 punkto b papunktyje nurodytu atveju ne vėliau kaip per 9 mėnesius nuo informacijos gavimo dienos, o vėliau – prireikus, bet ne rečiau kaip kas ketverius metus, Vyriausybės tvirtinamose ypatingos svarbos subjektų atsparumo stiprinimo gairėse nustatyta tvarka atlikti ypatingos svarbos subjekto rizikos vertinimą;
Adopted / register number of the citing law: Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymas

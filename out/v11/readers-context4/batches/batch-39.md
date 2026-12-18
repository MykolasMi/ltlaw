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

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
65 straipsnis. Procedūrų atlikimas elektroninėmis priemonėmis
1. Lietuvos Respublikos kompetentingos institucijos ir Kontaktinis centras užtikrina, kad visi reikalavimai, procedūros ir formalumai, susiję su šiame įstatyme nustatytai […]
2. Gavus dokumentus šio straipsnio 1 dalyje nurodytu būdu ir esant būtinybei ar jeigu kyla pagrįstų abejonių, Lietuvos Respublikos kompetentingos institucijos gali prašyt […]
3. Šio straipsnio 1 ir 2 dalys netaikomos profesinės adaptacijos laikotarpio įvykdymui ar profesinio tinkamumo testo atlikimui.
4. Atliekant šio straipsnio 1 dalyje numatytas procedūras Lietuvos Respublikoje gali būti priimamas saugus elektroninis parašas, atitinkantis Lietuvos Respublikos elektro […]
5. Šio įstatymo 9 straipsnio 8 dalyje ir 51 straipsnyje nustatytų procedūrinių laikotarpių pradžia yra asmens paraiškos arba bet kokio trūkstamo dokumento pateikimo Konta […]
6. Lietuvos Respublikos kompetentingos institucijos prašymas pateikti patvirtintas dokumentų kopijas, kaip nurodyta šio straipsnio 2 dalyje, nelaikomas prašymu pateikti t […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo įstatymo
1 priedas
LIETUVOS RESPUBLIKOS reglamentuojamų profesinių kvalifikacijų pripažinimo ĮSTATYMO 4 STRAIPSNIO 5 DALIES SĄLYGAS ATITINKANČIŲ PROFESINIŲ ASOCIACIJŲ ARBA ORGANIZACIJŲ SĄRA […]
AIRIJA
1. Airijos privilegijuotų apskaitininkų institutas (taikoma tik sąskaitų audito veiklai).
2. Airijos atestuotų valstybės apskaitininkų institutas (taikoma tik sąskaitų audito veiklai).
3. Atestuotų apskaitininkų asociacija (taikoma tik sąskaitų audito veiklai).
4. Airijos inžinierių institucija.
5. Airijos planavimo institutas.
6. Jungtinės Karalystės asociacijos ir organizacijos, kurių nariais yra ir Airijos piliečiai:
1) Anglijos ir Velso privilegijuotų apskaitininkų institutas;
2) Škotijos privilegijuotų apskaitininkų institutas;
3) Aktuarų institutas;
4) Aktuarų fakultetas;
5) Vadybos apskaitininkų privilegijuotasis institutas;
6) Diplomuotų sekretorių ir administratorių institutas;
7) Karališkasis miestų planavimo institutas;
8) Karališkoji diplomuotų ekspertų institucija;
9) Privilegijuotasis statybos institutas.
JUNGTINĖ KARALYSTĖ
1. Anglijos ir Velso privilegijuotų apskaitininkų institutas.
2. Škotijos privilegijuotų apskaitininkų institutas.
3. Airijos privilegijuotų apskaitininkų institutas.
4. Atestuotų apskaitininkų privilegijuotoji asociacija.
5. Nuostolių nustatymo ekspertų privilegijuotasis institutas.
6. Vadybos apskaitininkų privilegijuotasis institutas.
7. Diplomuotų sekretorių ir administratorių institutas.
8. Privilegijuotasis draudimo institutas.
9. Aktuarų institutas.
10. Aktuarų fakultetas.
11. Privilegijuotasis bankininkų institutas.
12. Škotijos bankininkų institutas.
13. Karališkoji diplomuotų ekspertų institucija.
14. Karališkasis miestų planavimo institutas.
15. Privilegijuotoji fizioterapijos draugija.
16. Karališkoji chemijos draugija.
17. Britų psichologijos draugija.
18. Bibliotekų asociacija.
19. Diplomuotų miškininkų institutas.
20. Privilegijuotasis statybos institutas.
21. Inžinerijos taryba.
22. Energetikos institutas.
23. Statybinės inžinerijos institucija.
24. Inžinierių statybininkų institucija.
25. Kasybos inžinierių institucija.
26. Kasybos ir metalurgijos institucija.
27. Inžinierių elektrikų institucija.
28. Dujų inžinierių institucija.
29. Inžinierių mechanikų institucija.
30. Chemijos inžinierių institucija.
31. Gamybos inžinierių institucija.
32. Jūrų inžinierių institucija.
33. Karališkoji karinių laivų architektų institucija.
34. Karališkoji aeronautikos draugija.
35. Metalų institutas.
36. Privilegijuotoji pastatų tinklų inžinierių institucija.
37. Matavimų ir kontrolės institutas.
38. Britų kompiuterių draugija.
1 priedo redakcija, įsigaliojanti Jungtinės Didžiosios Britanijos ir Šiaurės Airijos Karalystės išstojimo iš Europos Sąjungos dieną:
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo įstatymo
1 priedas
LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMO 4 STRAIPSNIO 5 DALIES SĄLYGAS ATITINKANČIŲ PROFESINIŲ ASOCIACIJŲ ARBA ORGANIZACIJŲ SĄRA […]
AIRIJA
1. Airijos privilegijuotų apskaitininkų institutas (taikoma tik sąskaitų audito veiklai).
2. Airijos atestuotų valstybės apskaitininkų institutas (taikoma tik sąskaitų audito veiklai).
3. Atestuotų apskaitininkų asociacija (taikoma tik sąskaitų audito veiklai).
4. Airijos inžinierių institucija.
5. Airijos planavimo institutas.
6. Jungtinės Karalystės asociacijos ir organizacijos, kurių nariais yra ir Airijos piliečiai:
1) Anglijos ir Velso privilegijuotų apskaitininkų institutas;
2) Škotijos privilegijuotų apskaitininkų institutas;
3) Aktuarų institutas;
4) Aktuarų fakultetas;
5) Vadybos apskaitininkų privilegijuotasis institutas;
6) Diplomuotų sekretorių ir administratorių institutas;
7) Karališkasis miestų planavimo institutas;
8) Karališkoji diplomuotų ekspertų institucija;
9) Privilegijuotasis statybos institutas.
Priedo pakeitimai:
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo įstatymo
2 priedas
VEIKLA, SUSIJUSI SU LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMO 17 STRAIPSNYJE NURODYTOMIS PROFESINĖS PATIRTIES KATEGORIJOMIS
I sąrašas
Pagrindinės grupės, apibūdintos Direktyva 64/427/EEB su pakeitimais, padarytais Direktyvomis 69/77/EEB, 68/366/EEB ir 82/489/EEB
1
Direktyva 64/427/EEB
(Liberalizavimo direktyva 64/429/EEB)
NICE nomenklatūra (atitinka ISIC pagrindines grupes 23–40)
Pagrindinė grupė
23 tekstilės pramonė
232 tekstilės audinių gamyba ir apdirbimas vilnoniams audiniams austi skirtomis mašinomis
233 tekstilės audinių gamyba ir apdirbimas medvilniniams audiniams austi skirtomis mašinomis
234 tekstilės audinių gamyba ir apdirbimas šilkiniams audiniams austi skirtomis mašinomis
235 tekstilės audinių gamyba ir apdirbimas lininiams audiniams ir audiniams iš kanapių austi skirtomis mašinomis
236 kitų tekstilės pluoštų gamyba (džiutas, tvirti plaušai ir pan.), virvės
237 megztų ir nertų gaminių gamyba
238 tekstilės apdaila
239 kitų tekstilės gaminių gamyba
Pagrindinė grupė
24 avalynės, drabužių ir patalynės gamyba
241 mašininė avalynės gamyba (išskyrus gamybą iš gumos ir veltinio)
242 rankų darbo avalynės gamyba ir taisymas
243 drabužių (išskyrus kailinius) gamyba
244 čiužinių ir patalynės gamyba
245 odos ir kailių pramonė
Pagrindinė grupė
25 medienos ir kamščių pramonė, išskyrus baldų gamybą
251 medienos pjovimas ir pramoninis paruošimas
252 pusgaminių iš medienos gamyba
253 medinių statybinių komponentų, įskaitant medžiagą grindims, serijinė gamyba
254 medinių dėžių gamyba
255 kitų medinių gaminių (išskyrus baldus) gamyba
259 dirbinių iš šiaudelių, kamščiamedžio žievės, pintinių gaminių, dirbinių iš karklo vytelių ir rotango gamyba; šepečių gamyba
Pagrindinė grupė
26 260 medinių baldų gamyba
Pagrindinė grupė
27 popieriaus ir popieriaus dirbinių pramonė
271 medienos, popieriaus ir kartono pramonė
272 popieriaus ir kartono perdirbimas ir dirbinių iš medienos gamyba
Pagrindinė grupė
28 280 spausdinimas, leidyba ir giminingos pramonės šakos
Pagrindinė grupė
29 odos pramonė
291 odų rauginimas ir odos galutinis apdorojimas
292 odos dirbinių gamyba
Ex pagrindinė grupė
30 guminių ir plastikinių dirbinių pramonė, gaminiai iš dirbtinio pluošto ir krakmolo
301 gumos ir asbesto perdirbimas
302 plastiko perdirbimas
303 dirbtinio pluošto gamyba
Ex pagrindinė grupė
31 chemijos pramonė
311 cheminių medžiagų gamyba ir tolesnis tokių medžiagų perdirbimas
312 cheminių produktų, skirtų daugiausia pramoniniams ir žemės ūkio tikslams (įskaitant augalinės arba gyvulinės kilmės riebalų ir aliejų, patenkančių į ISIC klasifikacij […]
313 cheminių produktų, daugiausia skirtų namų ūkiui arba raštinei (išskyrus vaistinių ir farmacijos produktų gamybą (ex ISIC klasifikacijos 319 grupė), gamyba
Pagrindinė grupė
32 320 naftos pramonė
Pagrindinė grupė
33 nemetalinių mineralinių produktų pramonė
331 gaminių iš statybinio molio gamyba
332 stiklo ir stiklo dirbinių gamyba
333 keramikos dirbinių, įskaitant ugniai atsparius gaminius, gamyba
334 cemento, kalkių ir gipso gamyba
335 statybinių medžiagų iš betono, cemento ir gipso gamyba
339 akmens darbai ir kitų nemetalinių mineralinių dirbinių gamyba
Pagrindinė grupė
34 juodųjų ir ne juodųjų metalų gamyba ir pirminė transformacija
341 geležies ir plieno gamyba (kaip nustatyta Europos anglių ir plieno bendrijos steigimo sutartyje, įskaitant bendras su plieno ir kokso darbais susijusias įmones)
342 plieno vamzdžių gamyba
343 vielos valcavimas, šaltasis valcavimas, šaltasis siaurų juostų valcavimas, šaltasis formavimas
344 ne juodųjų metalų gamyba ir pirminė transformacija
345 ne juodųjų metalų gamyba ir pirminė transformacija
Pagrindinė grupė
35 metalo dirbinių (išskyrus mašinas ir transporto įrenginius) gamyba
351 kalimas, sunkusis štampavimas ir sunkusis presavimas
352 antrinė transformacija ir paviršiaus apdirbimas
353 metalinės struktūros
354 boilerių gamyba, pramoninės tuščiavidurės įrangos gamyba
355 instrumentų, įrankių ir gatavų metalo dirbinių gamyba (išskyrus elektrinius įrenginius)
359 pagalbiniai mechaniniai mašinų statybos darbai
Pagrindinė grupė
36 kitų, ne elektrinių, mašinų gamyba
361 žemės ūkio mašinų ir traktorių gamyba
362 raštinės mašinų gamyba
363 metalinių ir kitų mašininių įrenginių bei vidaus įrenginių ir prietaisų šiems ir kitiems jėgos įrenginiams gamyba
364 tekstilės pramonės mašinų ir jų priedų gamyba, siuvimo mašinų gamyba
365 mašinų ir įrenginių maisto gamybos ir gėrimų pramonei, chemijos pramonei bei susijusioms pramonės šakoms gamyba
366 mašinų ir įrenginių kasykloms, geležies ir plieno liejimo darbams bei statybos pramonei gamyba, mechaninio valdymo įrenginių gamyba
367 perdavimo prietaisų gamyba
368 mašinų, skirtų kitiems specifiniams pramoniniams tikslams, gamyba
369 kitų, ne elektros, mašinų ir įrenginių gamyba
Pagrindinė grupė
37 elektros įrenginių pramonė
371 elektros laidų ir kabelių gamyba
372 elektros variklių, generatorių ir transformatorių, elektros srovės paskirstymo aparatūros ir kitų panašių įrenginių, skirtų elektros energijai tiekti, gamyba
373 elektros įrenginių, skirtų tiesioginiam komerciniam naudojimui, gamyba
374 telekomunikacijos įrangos, skaitiklių, kitų matavimo prietaisų ir elektromedicininės įrangos gamyba
375 elektroninės įrangos, radijo ir televizijos imtuvų audioaparatūros gamyba
376 elektros prietaisų, skirtų naudoti namų ūkyje, gamyba
377 lempų ir apšvietimo įrenginių gamyba
378 galvaninių baterijų ir akumuliatorių gamyba
379 specialistų atliekamas elektros įrenginių taisymas, surinkimas ir instaliavimas
Ex pagrindinė grupė
38 transporto priemonių gamyba
383 automobilių ir jų dalių gamyba
384 automobilių, motociklų ir dviračių remontas
385 motociklų, dviračių ir jų dalių gamyba
389 niekur kitur nepriskirtų transporto įrenginių gamyba
Pagrindinė grupė
39 įvairiarūšės pramonės šakos
391 tiksliųjų įrankių ir matavimo bei tikrinimo instrumentų gamyba
392 medicinai skirtų chirurginių įrankių ir įrenginių bei ortopedinių prietaisų (išskyrus ortopedinę avalynę) gamyba
393 fotografavimo ir optinių įrenginių gamyba
394 rankinių ir kitų laikrodžių gamyba ir remontas
395 juvelyrinių dirbinių ir tauriųjų metalų gamyba
396 muzikos instrumentų gamyba ir remontas
397 žaidimų, žaislų, gaminių, skirtų sportui ir atletikai, gamyba
399 kitos pramonės šakos
Pagrindinė grupė
40 statyba
400 statyba (nespecializuota), demontavimas
401 pastatų statyba (gyvenamųjų namų arba pan.)
402 civilinė statyba; tiltų statyba, kelių, geležinkelių ir pan. tiesimas
403 instaliacijos darbai
404 apdailos ir baigiamieji darbai
2
Direktyva 68/366/EEB
(Liberalizavimo direktyva 68/365/EEB)
NICE nomenklatūra
Pagrindinė grupė
20A 200 gyvulinių ir augalinių riebalų bei aliejaus gamyba
20B maisto produktų gamyba (išskyrus gėrimų gamybą)
201 mėsos gamyba, paruošimas ir konservavimas
202 pieno produktų gamyba
203 vaisių ir daržovių perdirbimas ir konservavimas
204 žuvies ir kitų jūros produktų perdirbimas ir konservavimas
205 grūdų malimo produktų gamyba
206 konditerijos kepinių, įskaitant džiūvėsėlius ir sausainius, gamyba
207 cukraus gamyba
208 kakavos, šokolado ir cukraus saldumynų gamyba
209 kitų, niekur nepriskirtų, maisto produktų gamyba
Pagrindinė grupė
21 gėrimų gamyba
211 etilo alkoholio gamyba iš fermentuotų medžiagų, mielių ir spirito
212 vyno ir kitų nesalyklinių alkoholinių gėrimų gamyba
213 alaus ir salyklo gamyba
214 gaiviųjų ir angliarūgštės prisotintų gėrimų gamyba
ex 30 gumos gaminių, plastikinių medžiagų, dirbtinio bei sintetinio plaušo ir krakmolo produktų gamyba
304 krakmolo produktų gamyba
3
Direktyva 82/489/EEB
ISIC nomenklatūra
Ex 855
kirpyklos (išskyrus pedikiūrininkų veiklą ir kosmetologų mokyklas)
II sąrašas
Direktyvų 75/368/EEB, 75/369/EEB ir 82/470/EEB pagrindinės grupės
1
Direktyva 75/368/EEB (5 straipsnio 1 dalyje minėtos veiklos rūšys)
ISIC nomenklatūra
Ex 04
žuvininkystė
043 vidaus vandenų žuvininkystė
Ex 38
transporto įrangos gamyba
381 laivų statyba ir remontas
382 geležinkelio įrangos gamyba
386 orlaivių (ir erdvėlaivių įrangos) gamyba
Ex 71
su transportu susijusi veikla ir kita veikla, išskyrus transportą, skirstoma į šias grupes:
ex 711 miegamųjų vagonų ir vagonų-restoranų priežiūra; geležinkelio parko priežiūra remonto depuose; vagonų valymas
ex 712 miesto, priemiestinio ir tarpmiestinio keleivių transporto parko priežiūra
ex 713 kito keleivinio sausumos transporto (pvz., automobiliai, turistiniai tarpmiestiniai autobusai, taksi automobiliai) priežiūra
ex 714 pagalbinių transporto paslaugų sričių (pvz., keliai, tuneliai ir mokamo važiavimo tiltai, prekių sandėliai, automobilių stovėjimo aikštelės, autobusų ir tramvajų p […]
ex 716 veiklos, susijusios su vidaus vandenų transportu (pvz., vandens kelių, uostų ir kitų vidaus vandenų transporto įrenginių eksploatavimas ir priežiūra; vilkimo ir lo […]
73
ryšiai: pašto paslaugos ir telekomunikacijos
Ex 85
asmeninės paslaugos
854 skalbyklos ir skalbimo paslaugos, sausasis cheminis valymas ir dažymas
ex 856 fotografijos studijos: portretinė ir komercinė fotografija, išskyrus nuotraukas leidybai
ex 859 niekur kitur nepriskirtos asmeninės paslaugos (tik pastatų priežiūra ir valymas arba aprūpinimas laikina buveine)
2
Direktyva 75/369/EEB (6 straipsnis: jeigu veiklos rūšis laikoma pramoninio arba smulkiojo amato pobūdžio)
ISIC nomenklatūra
Šios kilnojamosios veiklos rūšys:
a) prekių pirkimas ir pardavimas:
– verčiantis išvažiuojamojo prekybininko, gatvės prekiautojo ar prekiautojo išnešiojamosiomis prekėmis veikla (ex ISIC 612 grupė),
– dengtose turgavietėse, neturinčiose nuolatinės stacionarios įrangos, ir po atviru dangumi esančiose turgavietėse;
b) veiklos rūšys, kurioms taikomos jau patvirtintos nacionalinės priemonės, aiškiai atmetančios vertimąsi tokių rūšių kilnojamąja veikla ar nemininčios jo.
3
Direktyva 82/470/EEB (6 straipsnio 1 ir 3 dalys)
ISIC nomenklatūros 718 ir 720 grupės
Veiklos rūšys, kurias konkrečiai sudaro:
– pavienių ar grupinių dalykų (transporto, maitinimo, apgyvendinimo, ekskursijų ir pan.) organizavimas, siūlymas parduoti ar pardavimas tiesiogiai ar pagal užsakymą kelio […]
– tarpininkavimo veikla tarp įvairių transporto rūšių tiekėjų ir asmenų, persiunčiančių arba gaunančių prekes ir atliekančių įvairias kitas susijusias veiklos rūšis:
aa) savininkų vardu sudarant sutartis su transporto rangovais;
bb) pasirenkant savininkams pelningiausią transportavimo būdą, įmonę ir maršrutą;
cc) tvarkant transporto panaudojimo techninius aspektus (pvz., įpakavimą, reikalingą transportuoti) ir atliekant įvairius darbus, būdingus transportui (pvz., užtikrinant  […]
dd) užbaigiant su transportu susijusius formalumus, pvz., kelionės sąskaitų projektų parengimas; surenkant ir išskirstant krovinius;
ee) koordinuojant įvairias transportavimo stadijas, užtikrinant tranzitą, perkrovimą ir kitas galutines operacijas;
ff) tvarkant krovinius ir vežėjus bei transporto priemones prekes persiunčiantiems arba jas gaunantiems asmenims:
– transporto išlaidų ir detalių sąskaitų patikrinimo įvertinimas,
– tam tikrų laikinų arba nuolatinių priemonių (derinamų su uosto vadovybe, dirbančiais laivuose smulkių prekių pardavėjais ir pan.) priėmimas laivo savininko ar jūrų tran […]
(2 straipsnio A punkto a, b ir d papunkčiuose išvardytos veiklos rūšys).
III sąrašas
Direktyvos 64/222/EEB, 68/364/EEB, 68/368/EEB, 75/368/EEB, 75/369/EEB, 70/523/EEB ir 82/470/EEB
1
Direktyva 64/222/EEB
(Liberalizavimo direktyvos 64/223/EEB ir 64/224/EEB)
1. Asmenų, turinčių savarankišką didmeninės prekybos verslą, išskyrus didmeninę prekybą vaistais ir vaistiniais preparatais, nuodingosiomis bei patogeninėmis medžiagomis  […]
2. Profesionali tarpininko, kuris yra vieno ar kelių asmenų įgaliotas ir kuriam pavesta derėtis ar sudaryti komercinius sandorius tų asmenų vardu, veikla.
3. Profesionali tarpininko, kuris, neturėdamas nurodymo nuolat tai daryti, suveda asmenis, norinčius sudaryti abipusę tiesioginę sutartį, arba tvarko jų komercinius sando […]
4. Profesionali tarpininko, kuris sudaro komercinius sandorius su kitais savo vardu, veikla.
5. Profesionali tarpininko, kuris kitų vardu dalyvauja didmeninės prekybos aukcionuose, veikla.
6. Profesionali tarpininko, užsiimančio išnešiojamąja prekyba, veikla.
7. Profesionalią veiklą vykdančio vienoje ar keliose pramonės, prekybos ar smulkiojo verslo įmonėse įdarbinto tarpininko paslaugų teikimas.
2
Direktyva 68/364/EEB
(Liberalizavimo direktyva 68/363/EEB)
Ex ISIC 612 grupė: mažmeninė prekyba
012
žemės ūkio technikos nuoma
640
nekilnojamasis turtas, turto nuoma
713
automobilių, vežimų ir arklių nuoma
718
keleivinių ir krovininių vagonų nuoma
839
technikos nuoma komercinėms įmonėms
841
kino teatro bilietų pardavimas ir kino filmų nuoma
842
teatro bilietų pardavimas ir teatro įrangos nuoma
843
valčių, dviračių, įgūdžius formuojančių žaidimų automatų,
veikiančių su monetomis, nuoma
853
kambarių su baldais nuoma
854
išskalbtos patalynės nuoma
859
drabužių nuoma
3
Direktyva 68/368/EEB
(Liberalizavimo direktyva 68/367/EEB)
ISIC nomenklatūra
ISIC ex pagrindinė 85 grupė
1. Restoranai, kavinės, užeigos ir kitos vietos, kuriose geriama ir valgoma (ISIC 852 grupė).
2. Viešbučiai, namai, kuriuose nuomojami kambariai, stovyklos ir kitos apgyvendinimo vietos (ISIC 853 grupė).
4
Direktyva 75/368/EEB (7 straipsnis)
Visos Direktyvos 75/368/EEB priede išvardytos veiklos rūšys, išskyrus šios direktyvos 5 straipsnio 1 dalyje išvardytas veiklos rūšis (šio priedo II sąrašo 1 punktas)
ISIC nomenklatūra
Ex 62
bankai ir kitos finansų įstaigos
ex 620 patentų pirkimo ir licencijavimo bendrovės
Ex 71
transportas
ex 713 keleivinis transportas, išskyrus vežimą automobiliais
ex 719 skystų angliavandenilių ir kitų skystų cheminių produktų gabenimas vamzdynais
Ex 82
bendruomenei teikiamos paslaugos
827 bibliotekos, muziejai, botanikos ir zoologijos sodai
Ex 84
poilsio organizavimo paslaugos
843 niekur nepriskirtos poilsio ir pasilinksminimo paslaugos:
– sporto veikla (sporto aikštelės, organizaciniai sporto renginiai ir kt.), išskyrus sporto instruktorių veiklą,
– lenktynės (lenktyninių žirgų arklidės, lenktynių aikštės, hipodromai ir kt.),
– kita poilsio ir pasilinksminimo veikla (cirkai, pramogų parkai ir kitos pramogos).
Ex 85
asmeninės paslaugos
ex 851 namų ūkio paslaugos
ex 855 grožio salonai ir manikiūrininko paslaugos, išskyrus pedikiūrininkų ir profesionalių kosmetologų bei kirpėjų rengimo mokyklų paslaugas
ex 859 niekur kitur nepriskirtos asmeninės paslaugos, išskyrus sportą ir viduriniojo medicinos personalo masažuotojų ir kalnų vedlių paslaugas, skirstomos į šias grupes:
– dezinfekcija ir kova su kenkėjais,
– drabužių nuoma ir sandėliavimo įranga,
– vedybų biurų ir panašios paslaugos,
– astrologija, ateities spėjimas ir panašios paslaugos,
– sanitarijos paslaugos ir susijusi veikla,
– laidojimo paslaugos ir kapinių priežiūra,
– kurjerių ir vertėjų gidų paslaugos.
5
Direktyva 75/369/EEB (5 straipsnis)
Šios kilnojamosios veiklos rūšys:
a) prekių pirkimas ir pardavimas:
– verčiantis išvažiuojamojo prekybininko, gatvės prekiautojo ar prekiautojo išnešiojamosiomis prekėmis veikla (ex ISIC 612 grupė),
– dengtose turgavietėse, neturinčiose nuolatinės stacionarios įrangos, ir po atviru dangumi esančiose turgavietėse;
b) veiklos rūšys, kurioms taikomos jau patvirtintos nacionalinės priemonės, aiškiai atmetančios vertimąsi tokių rūšių kilnojamąja veikla ar nemininčios jo.
6
Direktyva 70/523/EEB
Asmenų, turinčių savarankišką didmeninės prekybos anglimis verslą, ir tarpininkų prekybos anglimis versle veikla (ex 6112 grupė, ISIC nomenklatūra)
7
Direktyva 82/470/EEB (6 straipsnio 2 dalis)
(2 straipsnio A punkto c ir e papunkčiuose, B punkto b papunktyje ir C bei D punktuose išvardytos veiklos rūšys)
Šios veiklos rūšys ypač turi apimti:
– geležinkelių transporto arba vagonų, skirtų žmonėms arba prekėms pervežti, nuomą,
– tarpininkavimo veiklą parduodant, perkant ar nuomojant laivus,
– emigrantų pervežimo sutarčių sudarymą bei tvarkymą ir derybas dėl tokių sutarčių,
– visų depozitoriaus vardu atiduotų saugoti daiktų ir prekių, tikrinamų arba netikrinamų muitinėje, saugomų specializuotuose arba bendros paskirties sandėliuose, baldų sa […]
– prekių čekių už saugomus daiktus arba prekes perdavimą jų depozitoriams,
– laikinai saugomų naminių gyvulių, belaukiant jų pardavimo arba pakeliui į pardavimo vietą arba iš jos, aprūpinimą laikymo užtvarais, pašaru ir pardavimo žiedais,
– motorinių transporto priemonių patikrinimą arba techninį įvertinimą,
– prekių matavimą, svėrimą ir įvertinimą.
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo įstatymo
3 priedas
PRIPAŽINIMAS REMIANTIS BŪTINIAUSIŲ RENGIMO REIKALAVIMŲ DERINIMU
3.1. MEDICINOS GYDYTOJAS
3.1.1. Pagrindinių medicinos studijų formalios kvalifikacijos įrodymai
Lentelė. Pagrindinių medicinos studijų formalios kvalifikacijos įrodymų pavadinimai
Eil. Nr.
Valstybė
Formalios kvalifikacijos
įrodymas
Kvalifikaciją suteikianti
institucija
Kvalifikacijos
pažymėjimas
Atskaitos data
1.
Belgija /
België /
Belgique / Belgien
Diploma van arts / Diplôme de docteur en médecine
Diplôme de „médecin“ / Master in de geneeskunde
– Les universités / De universiteiten
– Le Jury compétent d'enseignement de la Communauté française / De bevoegde Examencommissie van de Vlaamse Gemeenschap
1976 m. gruodžio 20 d.
2.
Bulgarija /
България
Диплома за висше образование на образователно-квалификационна степен „магистър“ по „Медицина“ и професионална квалификация „Магистър-лекар“
Университет
2007 m. sausio 1 d.
3.
Čekija /
Česko
Diplom o ukončení studia ve studijním programu všeobecné lékařství (doktor medicíny, MUDr.)
Lékářská fakulta univerzity v
České republice
2004 m. gegužės 1 d.
4.
Danija /
Danmark
Bevis for kandidatuddannelsen i medicin (cand.med.)
Bevis for bestået lægevidenskabelig embedseksamen (cand.med.)
Universitet
1. Autorisation som læge
2. Tilladelse til selvstændigt virke som læge
1976 m. gruodžio 20 d.
5.
Vokietija /
Deutschland
– Zeugnis über die Ärztliche Prüfung
– Zeugnis über die Ärztliche Staatsprüfung und Zeugnis über die Vorbereitungszeit als Medizinalassistent, soweit diese nach den deutschen Rechtsvorschriften noch für den  […]
Zuständige Behörden
1976 m. gruodžio 20 d.
6.
Estija / Eesti
Arstikraad
Degree in Medicine (MD)
Diplom arstiteaduse õppekava läbimise kohta
Tartu Ülikool
2004 m. gegužės 1 d.
7.
Graikija / Ελλάς
Πτυχίo Iατρικής
– Iατρική Σχoλή Παvεπιστηµίoυ,
– ΣχoλήΕπιστηµώv Υγείας, Τµήµα Iατρικής Παvεπιστηµίoυ
1981 m. sausio 1 d.
8.
Ispanija / España
Título de Licenciado en Medicina y Cirugía
Título de Licenciado en Medicina
Título de Graduado / a en Medicina
– Ministerio de Educación y Cultura
– El rector de una Universidad
1986 m. sausio 1 d.
9.
Prancūzija /
France
Diplôme d'État de docteur en Médecine
Diplôme de fin de deuxième cycle des études médicales (7 pastaba)
Universités
1976 m. gruodžio 20 d.
10.
Kroatija /
Hrvatska
Diploma „doktor medicine / doktorica medicine“
Medicinski fakulteti sveučilišta u Republici Hrvatskoj
2013 m. liepos 1 d.
11.
Airija / Ireland
Primary qualification
Competent examining body
Certificate of experience
1976 m. gruodžio 20 d.
12.
Italija / Italia
Diploma di laurea in medicina e chirurgia
Università
Diploma di abilitazione all'esercizio della medicina e chirurgia
(9 pastaba)
1976 m. gruodžio 20 d.
13.
Kipras / Κύπρος
Πιστοποιητικό Εγγραφής Ιατρού
Πτυχίο Ιατρικής
Ιατρικό Συµβούλιο
Ιατρικη σχολη πανεπιστη μιου κυπρου (1 pastaba)
Ευρωπαϊκό Πανεπιστήμιο Κύπρου
(2 pastaba)
Πανεπιστήμιο Λευκωσίας (3 pastaba)
2004 m. gegužės 1 d.
14.
Latvija
ārsta diploms
Universitātes tipa augstskola
Universitāte
2004 m. gegužės 1 d.
15.
Lietuva
1. Aukštojo mokslo diplomas, nurodantis suteiktą gydytojo kvalifikaciją
2. Magistro diplomas (medicinos magistro kvalifikacinis laipsnis ir gydytojo kvalifikacija)
Universitetas
1. Internatūros pažymėjimas, nurodantis suteiktą medicinos gydytojo profesinę kvalifikaciją
2. Internatūros pažymėjimas (medicinos gydytojo profesinė kvalifikacija)
2004 m. gegužės 1 d.
16.
Liuksemburgas / Luxembourg
Diplôme d'État de docteur en médecine, chirurgie et accouche- ments
Jury d'examen d'Etat
Certificat de stage
1976 m. gruodžio 20 d.
17.
Vengrija /
Magyarország
Okleveles orvosdoktor oklevél (dr. med)
Egyetem
2004 m. gegužės 1 d.
18.
Malta
Lawrja ta' Tabib tal-Mediċina u
l-Kirurġija
Università ta' Malta
Ċertifikat ta' reġistrazzjoni maħruġ mill-Kunsill Mediku
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Getuigschrift van met goed gevolg afgelegd artsexamen
Master of Science in de
Geneeskunde (8 pastaba)
Faculteit Geneeskunde
1976 m. gruodžio 20 d.
20.
Austrija /
Österreich
Urkunde über die Verleihung des akademischen Grades Doktor der gesamten Heilkunde (bzw. Doctor medicinae universae, Dr. med. univ.)
Medizinische Fakultät einer Universität, bzw. Medizinische Universität
1994 m. sausio 1 d.
21.
Lenkija / Polska
Dyplom ukończenia studiów wyższych na kierunku lekarskim z tytułem „lekarza“
Szkoły wyższe
Świadectwo złożenia Lekarskiego Egzaminu Państwowego (4 pastaba) / Świadectwo złożenia Lekarskiego Egzaminu Końcowego (5 pastaba)
Zaświadczenie o ukończeniu stażu podyplomowego
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
Carta de Curso de licenciatura em medicina
Certificado de mestrado integrado em medicina
Universidades
Certificado emitido pela Ordem dos Médicos
1986 m. sausio 1 d.
23.
Rumunija /
România
Diplomă de licenţă de doctor medic
Diploma de licenţă și master
(6 pastaba)
Universităţi
Ministerul Educaţiei Naţionale (6 pastaba)
2007 m. sausio 1 d.
24.
Slovėnija /
Slovenija
Diploma, s katero se podeljuje strokovni naslov „doktor medicine / doktorica medicine“
Univerza
Potrdilo o Opravljenem Strokovnem Izpitu za Poklic
Zdravnik / Zdravnica
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
DIPLOM všeobecné lekárstvo doktor všeobecného lekárstva („MUDr.“)
Univerzita
2004 m. gegužės 1 d.
26.
Suomija /
Suomi / Finland
Lääketieteen lisensiaatin tutkinto / Medicine licentiatexamen
Yliopisto
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Läkarexamen
Universitet eller högskola
Bevis om legitimation som läkare, utfärdat av Socialstyrelsen
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United
Kingdom
Primary qualification (10 pastaba)
Competent examining body
Certificate of experience
1976 m. gruodžio 20 d.
Pastabos:
1. Nuo 2013 m. rugsėjo mėn.
2. Nuo 2013 m. rugsėjo mėn.
3. Nuo 2014 m. spalio mėn.
4. Iki 2012 m.
5. Nuo 2013 m.
6. Nuo 2011 m.
7. Nuo 2003–2004 m. iki 2013–2014 m.
8. Nuo 2001–2002 m.
9. Iki 2020 m. balandžio 2 d.
10. Išduoti iki 2021 m. sausio 1 d.
3.1.2. Gydytojų specialistų formalios kvalifikacijos įrodymai
Lentelė. Gydytojų specialistų formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikaciją suteikianti institucija
Atskaitos data
1.
Belgija /
België /
Belgique / Belgien
Bijzondere beroepstitel van geneesheer-specialist / Titre professionnel particulier de médecin spécialiste
Minister bevoegd voor Volksgezondheid / Ministre de la Santé publique (9 pastaba)
Departement Zorg van het Vlaams Ministerie van Welzijn, Volksgezondheid en Gezin / Ministre de la Communauté française compétent pour l'agrément des professionnels de soi […]
1976 m. gruodžio 20 d.
2.
Bulgarija /
България
Свидетелство за призната специалност
Университет
2007 m. sausio 1 d.
3.
Čekija /
Česko
Diplom o specializaci
Ministerstvo zdravotnictví
2004 m. gegužės 1 d.
4.
Danija /
Danmark
Bevis for tilladelse til at betegne sig som speciallæge
Sundhedsstyrelsen
Styrelsen for Patientsikkerhed
1976 m. gruodžio 20 d.
5.
Vokietija /
Deutschland
Fachärztliche Anerkennung
Landesärztekammer
1976 m. gruodžio 20 d.
6.
Estija / Eesti
Residentuuri lõpetamist tõendav tunnistus
Residentuuri lõputunnistus eriarstiabi erialal
Tartu Ülikool
2004 m. gegužės 1 d.
7.
Graikija /
Ελλάς
Τίτλoς Iατρικής Ειδικότητας
1. Περιφέρεια
2. Νoµαρχιακή Αυτoδιoίκηση
3. Νoµαρχία
1981 m. sausio 1 d.
8.
Ispanija /
España
Título de Especialista
– Ministerio competente en el ámbito de la Educación / Universidades
– Ministerio competente en el ámbito de la Sanidad (4 pastaba)
1986 m. sausio 1 d.
9.
Prancūzija /
France
1. Certificat d’études spéciales de médecine accompagné du diplôme d’Etat de docteur en médecine
2. Attestation de médecin spécialiste qualifié accompagnée du diplôme d’Etat de docteur en médecine
3. Diplôme d’études spécialisées ou diplôme d’études spécialisées complémentaires qualifiant de médecine accompagné du diplôme d’Etat de docteur en médecine
1. Universités
2. Conseil de l'Ordre des médecins
3. Universités
1976 m. gruodžio 20 d.
10.
Kroatija /
Hrvatska
Diploma o specijalističkom usavršavanju
Ministarstvo nadležno za zdravstvo
2013 m. liepos 1 d.
11.
Airija /
Ireland
Certificate of Specialist doctor
Competent authority
1976 m. gruodžio 20 d.
12.
Italija / Italia
Diploma di medico specialista
Università
1976 m. gruodžio 20 d.
13.
Kipras /
Κύπρος
Πιστοποιητικό Αναγνώρισης Ειδικότητας
Ιατρικό Συµβούλιο
2004 m. gegužės 1 d.
14.
Latvija
1. „Sertifikāts“ – kompetentu iestāžu izsniegts dokuments, kas apliecina, ka persona ir nokārtojusi sertifikācijas eksāmenu specialitātē (5 pastaba)
2. Ārstniecības personas sertifikāts
Latvijas Ārstu biedrība
Latvijas Ārstniecības personu profesionālo organizāciju savienība (6 pastaba)
2004 m. gegužės 1 d.
15.
Lietuva
1. Rezidentūros pažymėjimas, nurodantis suteiktą gydytojo specialisto profesinę kvalifikaciją
2. Rezidentūros pažymėjimas (gydytojo specialisto profesinė kvalifikacija)
Universitetas
2004 m. gegužės 1 d.
16.
Liuksembur-gas / Luxem-bourg
1. Certificat de médecin spécialiste
2. Diplôme d’études spécialisées en médecine
1. Ministre de la Santé publique
2. Université du Luxembourg
1976 m. gruodžio 20 d.
2021 m. rugsėjo 15 d.
17.
Vengrija /
Magyaror-szág
Szakorvosi bizonyítvány
Nemzeti Vizsgabizottság
2004 m. gegužės 1 d.
18.
Malta
Ċertifikat ta' Speċjalista Mediku
Kumitat ta' Approvazzjoni dwar Speċjalisti
2004 m. gegužės 1 d.
19.
Nyderlandai / Nederland
Bewijs van inschrijving in een
Specialistenregister
Diploma geneeskundig specialist
– Medisch Specialisten Registratie Commissie (MSRC) van de Koninklijke Nederlandsche Maatschappij tot Bevordering der Geneeskunst
– Sociaal-Geneeskundigen Registratie Commissie (SGRC) van de Koninklijke Nederlandsche Maatschappij tot Bevordering der Geneeskunst
– Registratiecommissie Geneeskundig Specialisten (RGS) van de Koninklijke Nederlandsche Maats chappij tot Bevordering der Geneeskunst (1 pastaba)
1976 m. gruodžio 20 d.
20.
Austrija /
Österreich
Facharztdiplom
Österreichische Ärztekammer
1994 m. sausio 1 d.
21.
Lenkija /
Polska
Dyplom uzyskania tytułu specjalisty
Centrum Egzaminów Medycznych
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
Titulo de especialista
Ordem dos Médicos
1986 m. sausio 1 d.
23.
Rumunija /
România
Certificat de medic specialist
Ministerul Sănătăţii
2007 m. sausio 1 d.
24.
Slovėnija /
Slovenija
Potrdilo o opravljenem specialističnem izpitu
1. Ministrstvo za zdravje
2. Zdravniška zbornica Slovenije
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
Diplom o špecializácii
1. Slovenská zdravotnícka univerzita
2. Univerzita Komenského v Bratislave
3. Univerzita Pavla Jozefa Šafárika v Košiciach
2004 m. gegužės 1 d.
26.
Suomija /
Suomi /
Finland
Erikoislääkärin tutkinto / Specialläkarexamen (7 pastaba)
Erikoislääkärikoulutus / Specialistläkarutbildning (8 pastaba)
Yliopisto
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Bevis om specialkompetens som läkare, utfärdat av Socialstyrelsen
Socialstyrelsen
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United
Kingdom
Certificate of Completion of training (2 pastaba)
Postgraduate Medical Education and Training Board
General Medical Council
1976 m. gruodžio 20 d.
2010 m. balandžio 1 d.
Pastabos:
1. Nuo 2013 m. sausio mėn.
2. Išduoti iki 2021 m. sausio 1 d.
3. Nuo 2021 m. rugsėjo 15 d.
4. Nuo 2022 m. sausio 1 d.
5. Iki 2012 m. gruodžio 31 d.
6. Iki 2008 m. gruodžio 31 d.
7. Iki 2015 m. sausio 31 d.
8. Nuo 2015 m. vasario 1 d.
9. Iki 2014 m.
10. Nuo 2014 m.
3.1.3. Gydytojų specialistų studijų programų pavadinimai
1 lentelė. Anesteziologijos studijų programos ir bendrosios chirurgijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Anesteziologija
(minimali studijų trukmė – 3 metai)
Bendroji chirurgija
(minimali studijų trukmė – 5 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique / België /
Belgien
Anesthésie-réanimation /
Anesthesie-reanimatie
Chirurgie / Heelkunde
2.
Bulgarija /
България
Анестезиология и интензивно лечение
Хирургия
3.
Čekija /
Česko
Anesteziologie a intenzivní medicína
Chirurgie
4.
Danija / Danmark
Anæstesiologi
Kirurgi
5.
Vokietija /
Deutschland
Anästhesiologie
(Allgemeine) Chirurgie
6.
Estija / Eesti
Anestesioloogia
Üldkirurgia
7.
Graikija / Ελλάς
Αvαισθησιoλoγία
Χειρoυργική
8.
Ispanija / España
Anestesiología y Reanimación
Cirugía general y del aparato digestivo
9.
Prancūzija / France
Anesthésie-Réanimation
Chirurgie générale
10.
Kroatija / Hrvatska
Anesteziologija, reanimatologija i intenzivna medicina
Opća kirurgija
11.
Airija / Ireland
Anaesthesia (3 pastaba)
Anaesthesiology (4 pastaba)
General surgery
12.
Italija / Italia
Anestesia, rianimazione e terapia intensiva
Anestesia, rianimazione, terapia intensiva e del dolore (2 pastaba)
Chirurgia generale
13.
Kipras / Κύπρος
Αναισθησιολογία
Γενική Χειρουργική
14.
Latvija
Anestezioloģija un
reanimatoloģija
Ķirurģija
15.
Lietuva
Anesteziologija ir reanimatologija
Chirurgija
16.
Liuksemburgas / Luxembourg
Anesthésie-réanimation
Chirurgie générale
17.
Vengrija /
Magyarország
Aneszteziológia és intenzív
terápia
Sebészet
18.
Malta
Anesteżija u Kura Intensiva
Kirurġija Ġenerali
19.
Nyderlandai /
Nederland
Anesthesiologie
Heelkunde
20.
Austrija /
Österreich
Anästhesiologie und Intensivmedizin
– Chirurgie
– Allgemeinchirurgie und Viszeralchirurgie (1 pastaba)
21.
Lenkija / Polska
Anestezjologia i intensywna
terapia
Chirurgia ogólna
22.
Portugalija /
Portugal
Anestesiologia
Cirurgia geral
23.
Rumunija /
România
Anestezie şi terapie intensivă
Chirurgie generală
24.
Slovėnija /
Slovenija
Anesteziologija, reanimatologija in perioperativna intenzivna medicina
Splošna kirurgija
25.
Slovakija /
Slovensko
Anestéziológia a intenzívna medicína
Chirurgia
26.
Suomija / Suomi /
Finland
Anestesiologia ja tehohoito / Anestesiologi och intensivvård
Yleiskirurgia / Allmän kirurgi
27.
Švedija / Sverige
Anestesi och intensivvård
Kirurgi
28.
Jungtinė Karalystė /
United Kingdom
Anaesthetics (5 pastaba)
General surgery (5 pastaba)
Pastabos:
1. Nuo 2015 m. birželio mėn.
2. Nuo 2015 m. vasario mėn.
3. Iki 2018 m.
4. Nuo 2019 m.
5. Išduoti iki 2021 m. sausio 1 d.
2 lentelė. Neurochirurgijos studijų programos ir akušerijos ir ginekologijos studijų programos pavadinimai
Eil. Nr.
Valstybė
Neurochirurgija
(minimali studijų trukmė – 5 metai)
Akušerija ir ginekologija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique / België /
Belgien
Neurochirurgie
Gynécologie – obstétrique / Gynaecologie – verloskunde
2.
Bulgarija /
България
Неврохирургия
Акушерство и гинекология
3.
Čekija /
Česko
Neurochirurgie
Gynekologie a porodnictví
4.
Danija / Danmark
Neurokirurgi
Gynækologi og obstetrik
5.
Vokietija /
Deutschland
Neurochirurgie
Frauenheilkunde und Geburtshilfe
6.
Estija / Eesti
Neurokirurgia
Sünnitusabi ja günekoloogia
7.
Graikija / Ελλάς
Νευρoχειρoυργική
Μαιευτική-Γυvαικoλoγία
8.
Ispanija / España
Neurocirugía
Obstetricia y ginecología
9.
Prancūzija / France
Neurochirurgie
Gynécologie – obstétrique
10.
Kroatija / Hrvatska
Neurokirurgija
Ginekologija i opstetricija
11.
Airija / Ireland
Neurosurgery
Obstetrics and gynaecology
12.
Italija / Italia
Neurochirurgia
Ginecologia e ostetricia
13.
Kipras / Κύπρος
Νευροχειρουργική
Μαιευτική – Γυναικολογία
14.
Latvija
Neiroķirurģija
Ginekoloģija un dzemdniecība
15.
Lietuva
Neurochirurgija
Akušerija ir ginekologija
16.
Liuksemburgas /
Luxembourg
Neurochirurgie
Gynécologie – obstétrique
17.
Vengrija /
Magyarország
Idegsebészet
Szülészet-nőgyógyászat
18.
Malta
Newrokirurġija
Ostetriċja u Ġinekoloġija
19.
Nyderlandai /
Nederland
Neurochirurgie
Obstetrie en Gynaecologie
20.
Austrija / Österreich
Neurochirurgie
Frauenheilkunde und Geburtshilfe
21.
Lenkija / Polska
Neurochirurgia
Położnictwo i ginekologia
22.
Portugalija /
Portugal
Neurocirurgia
Ginecologia e obstetricia
23.
Rumunija /
România
Neurochirurgie
Obstetrică-ginecologie
24.
Slovėnija /
Slovenija
Nevrokirurgija
Ginekologija in porodništvo
25.
Slovakija /
Slovensko
Neurochirurgia
Gynekológia a pôrodníctvo
26.
Suomija / Suomi /
Finland
Neurokirurgia /
Neurokirurgi
Naistentaudit ja synnytykset / Kvinnosjukdomar och förlossningar
27.
Švedija / Sverige
Neurokirurgi
Obstetrik och gynekologi
28.
Jungtinė Karalystė /
United Kingdom
Neurosurgery (pastaba)
Obstetrics and gynaecology (pastaba)
Pastaba. Išduoti iki 2021 m. sausio 1 d.
3 lentelė. Vidaus ligų studijų programos ir oftalmologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Vidaus ligos
(minimali studijų trukmė – 5 metai)
Oftalmologija
(minimali studijų trukmė – 3 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique / België /
Belgien
Médecine interne / Inwendige geneeskunde
Ophtalmologie / Oftalmologie
2.
Bulgarija /
България
Вътрешни болести
Очни болести
3.
Čekija /
Česko
Vnitřní lékařství
Oftalmologie
4.
Danija / Danmark
Oftalmologi
5.
Vokietija /
Deutschland
Innere Medizin
Augenheilkunde
6.
Estija / Eesti
Sisehaigused
Oftalmoloogia
7.
Graikija / Ελλάς
Παθoλoγία (4 pastaba)
Εσωτερικησ Παθολογιασ (5 pastaba)
Οφθαλµoλoγία
8.
Ispanija / España
Medicina interna
Oftalmología
9.
Prancūzija / France
Médecine interne
Médecine interne et immunologie clinique (3 pastaba)
Ophtalmologie
10.
Kroatija / Hrvatska
Opća interna medicina
Oftalmologija i optometrija
11.
Airija / Ireland
General (Internal) Medicine
Ophthalmic surgery
Ophthalmology (1 pastaba)
12.
Italija / Italia
Medicina interna
Oftalmologia
13.
Kipras / Κύπρος
Παθoλoγία
Οφθαλµολογία
14.
Latvija
Internā medicīna
Oftalmoloģija
15.
Lietuva
Vidaus ligos
Oftalmologija
16.
Liuksemburgas /
Luxembourg
Médecine interne
Ophtalmologie
17.
Vengrija /
Magyarország
Belgyógyászat
Szemészet
18.
Malta
Mediċina Interna
Oftalmoloġija
19.
Nyderlandai /
Nederland
Interne geneeskunde
Oogheelkunde
20.
Austrija /
Österreich
Innere Medizin
Augenheilkunde und Optometrie
21.
Lenkija / Polska
Choroby wewnętrzne
Okulistyka
22.
Portugalija /
Portugal
Medicina interna
Oftalmologia
23.
Rumunija /
România
Medicină internă
Oftalmologie
24.
Slovėnija /
Slovenija
Interna medicina
Oftalmologija
25.
Slovakija /
Slovensko
Vnútorné lekárstvo
Oftalmológia
26.
Suomija / Suomi /
Finland
Sisätaudit / Inre medicin
Silmätaudit / Ögonsjukdomar
27.
Švedija / Sverige
Internmedicin
Ögonsjukdomar (oftalmologi)
28.
Jungtinė Karalystė /
United Kingdom
General (internal) medicine (2 pastaba)
Ophthalmology (2 pastaba)
Pastabos:
1. Nuo 1991–1992 m.
2. Išduoti iki 2021 m. sausio 1 d.
3. Nuo 2017–2018 m.
4. Iki 2018 m.
5. Nuo 2018 m.
4 lentelė. Otorinolaringologijos studijų programos ir vaikų ligų studijų programos pavadinimai
Eil.
Nr.
Valstybė
Otorinolaringologija
(minimali studijų trukmė – 3 metai)
Vaikų ligos
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Oto-rhino-laryngo-logie /
Otorhinolaryngologie
Pédiatrie / Pediatrie
2.
Bulgarija /
България
Ушно-носно-гърлени болести
Педиатрия
3.
Čekija /
Česko
Otorinolaryngologie (6 pastaba)
Otorinolaryngologie a chirurgie hlavy a krku (7 pastaba)
Dětské lékařství (4 pastaba)
Pediatrie (5 pastaba)
4.
Danija / Danmark
Oto-rhino-laryngologi
Pædiatri
5.
Vokietija /
Deutschland
Hals-Nasen-Ohrenheilkunde
Kinder- und Jugendmedizin
6.
Estija / Eesti
Otorinolarüngoloogia
Pediaatria
7.
Graikija / Ελλάς
Ωτoριvoλαρυγγoλoγία
Παιδιατρική
8.
Ispanija / España
Otorrinolaringología
Pediatría y sus áreas específicas
9.
Prancūzija / France
Oto-rhino-laryngologie
Pédiatrie
10.
Kroatija / Hrvatska
Otorinolaringologija
Pedijatrija
11.
Airija / Ireland
Otolaryngology
Paediatrics
12.
Italija / Italia
Otorinolaringoiatria
Pediatria
13.
Kipras / Κύπρος
Ωτορινολαρυγγολογία
Παιδιατρική
14.
Latvija
Otolaringoloģija
Pediatrija
15.
Lietuva
Otorinolaringologija
Vaikų ligos
16.
Liuksemburgas /
Luxembourg
Oto-rhino-laryngologie
Pédiatrie
17.
Vengrija /
Magyarország
Fül-orr-gégegyógyászat
Csecsemő- és gyermekgyógyászat
18.
Malta
Otorinolaringoloġija
Otorinolarinġoloġija – Kirurġija tar-Ras u l-Għonq (2 pastaba)
Pedjatrija
19.
Nyderlandai /
Nederland
Keel-neus-oorheelkunde
Kindergeneeskunde
20.
Austrija / Österreich
– Hals-, Nasen- und Ohrenkrankheiten
– Hals-, Nasen- und Ohrenheilkunde (1 pastaba)
Kinder- und Jugendheilkunde
21.
Lenkija / Polska
Otorynolaryngologia
Pediatria
22.
Portugalija /
Portugal
Otorrinolaringologia
Pediatria
23.
Rumunija /
România
Otorinolaringologie
Pediatrie
24.
Slovėnija /
Slovenija
Otorinolaringológija
Pediatrija
25.
Slovakija /
Slovensko
Otorinolaryngológia
Pediatria
26.
Suomija / Suomi /
Finland
Korva-, nenä- ja kurkkutaudit / Öron-, näs- och halssjukdomar
Lastentaudit / Barnsjukdomar
27.
Švedija / Sverige
Öron-, näs- och halssjukdomar (oto-rhino-laryngologi)
Barn- och ungdomsmedicin
28.
Jungtinė Karalystė /
United Kingdom
Otolaryngology (3 pastaba)
Paediatrics (3 pastaba)
Pastabos:
1. Nuo 2015 m. birželio mėn.
2. Nuo 2018 m. sausio 19 d.
3. Išduoti iki 2021 m. sausio 1 d.
4. Iki 2017 m. birželio 30 d.
5. Nuo 2017 m. liepos 1 d.
6. Iki 2014 m. sausio 31 d.
7. Nuo 2014 m. vasario 1 d.
5 lentelė. Pulmonologijos studijų programos ir urologijos studijų programos pavadinimai
Eil. Nr.
Valstybė
Pulmonologija
(minimali studijų trukmė – 4 metai)
Urologija
(minimali studijų trukmė – 5 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Pneumologie
Urologie
2.
Bulgarija /
България
Пневмология и фтизиатрия
Урология
3.
Čekija /
Česko
Pneumologie a ftizeologie
Urologie
4.
Danija / Danmark
Intern medicin: lungesygdomme
Urologi
5.
Vokietija /
Deutschland
– Pneumologie
– Innere Medizin und
Pneumologie (1 pastaba)
Urologie
6.
Estija / Eesti
Pulmonoloogia
Uroloogia
7.
Graikija / Ελλάς
Φυµατιoλoγία – Πvευµovoλoγία
Ουρoλoγία
8.
Ispanija / España
Neumología
Urología
9.
Prancūzija / France
Pneumologie
Chirurgie urologique
Urologie (4 pastaba)
10.
Kroatija / Hrvatska
Pulmologija
Urologija
11.
Airija / Ireland
Respiratory medicine
Urology
12.
Italija / Italia
Malattie dell'apparato respiratorio
Urologia
13.
Kipras / Κύπρος
Πνευµονολογία – Φυµατιολογία
Ουρολογία
14.
Latvija
Ftiziopneimonoloģija
Uroloģija
15.
Lietuva
Pulmonologija
Urologija
16.
Liuksemburgas / Luxembourg
Pneumologie
Urologie
17.
Vengrija / Magyarország
Tüdőgyógyászat
Urológia
18.
Malta
Mediċina Respiratorja
Uroloġija
19.
Nyderlandai / Nederland
Longziekten en tuberculose
Urologie
20.
Austrija / Österreich
– Lungenkrankheiten
– Innere Medizin und Pneumologie (2 pastaba)
Urologie
21.
Lenkija / Polska
Choroby płuc
Urologia
22.
Portugalija / Portugal
Pneumologia
Urologia
23.
Rumunija /
România
Pneumologie
Urologie
24.
Slovėnija / Slovenija
Pnevmologija
Urologija
25.
Slovakija / Slovensko
Pneumológia a ftizeológia
Urológia
26.
Suomija / Suomi / Finland
Keuhkosairaudet ja allergologia / Lungsjukdomar och allergologi
Urologia / Urologi
27.
Švedija / Sverige
Lungsjukdomar (pneumologi)
Urologi
28.
Jungtinė Karalystė /
United Kingdom
Respiratory medicine (3 pastaba)
Urology (3 pastaba)
Pastabos:
1. Nuo 2011 m. liepos mėn.
2. Nuo 2015 m. birželio mėn.
3. Išduoti iki 2021 m. sausio 1 d.
4. Nuo 2017–2018 m.
6 lentelė. Ortopedijos studijų programos ir patologinės anatomijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Ortopedija
(minimali studijų trukmė – 5 metai)
Patologinė anatomija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique / België /
Belgien
Chirurgie orthopédique /
Orthopedische heelkunde
Anatomie pathologique / Pathologische anatomie
2.
Bulgarija /
България
Ортопедия и травматология
Обща и клинична патология
3.
Čekija /
Česko
Ortopedie (5 pastaba)
Ortopedie a traumatologie pohybového ústrojí (6 pastaba)
Patologie
4.
Danija / Danmark
Ortopædisk kirurgi
Patologisk anatomi og cytology
5.
Vokietija /
Deutschland
– Orthopädie (und Unfallchirurgie)
– Orthopädie und Unfallchirurgie (1 pastaba)
Pathologie
6.
Estija / Eesti
Ortopeedia
Patoloogia
7.
Graikija / Ελλάς
Ορθoπεδική
Παθoλoγική Αvατoµική
8.
Ispanija / España
Cirugía ortopédica y traumatología
Anatomía patológica
9.
Prancūzija / France
Chirurgie orthopédique et traumatologie
Anatomie et cytologie pathologiques
10.
Kroatija / Hrvatska
Ortopedija i traumatologija
Patologija
Patologija i citologija (3 pastaba)
11.
Airija / Ireland
Trauma and orthopaedic surgery
Histopathology
12.
Italija / Italia
Ortopedia e traumatologia
Anatomia patologica
13.
Kipras / Κύπρος
Ορθοπεδική
Παθολογοανατοµία – Ιστολογία
14.
Latvija
Traumatoloģija un ortopēdija
Patoloģija
15.
Lietuva
Ortopedija ir traumatologija
Patologija
16.
Liuksemburgas /
Luxembourg
Orthopédie
Anatomie pathologique
17.
Vengrija /
Magyarország
Ortopédia és traumatológia
Patológia
18.
Malta
Kirurġija Ortopedika
Istopatoloġija
19.
Nyderlandai /
Nederland
Orthopedie
Pathologie
20.
Austrija / Österreich
– Orthopädie und Orthopädische Chirurgie
– Orthopädie und Traumatologie (2 pastaba)
– Pathologie
– Klinische Pathologie und Molekularpathologie (2 pastaba)
– Klinische Pathologie und Neuropathologie
21.
Lenkija / Polska
Ortopedia i traumatologia
narządu ruchu
Patomorfologia
22.
Portugalija /
Portugal
Ortopedia
Anatomia patologica
23.
Rumunija /
România
Ortopedie şi traumatologie
Anatomie patologică
24.
Slovėnija /
Slovenija
– Ortopedska kirurgija; Travmatologija
Patologija
25.
Slovakija /
Slovensko
Ortopédia
Patologická anatómia
26.
Suomija / Suomi /
Finland
Ortopedia ja traumatologia /
Ortopedi och traumatologi
Patologia / Patologi
27.
Švedija / Sverige
Ortopedi
Klinisk patologi
28.
Jungtinė Karalystė /
United Kingdom
Trauma and orthopaedic surgery
(4 pastaba)
Histopathology (4 pastaba)
Pastabos:
1. Nuo 2006 m. gegužės mėn.
2. Nuo 2015 m. birželio mėn.
3. Nuo 2015 m. lapkričio 3 d.
4. Išduoti iki 2021 m. sausio 1 d.
5. Iki 2013 m. spalio 1 d.
6. Nuo 2013 m. spalio 2 d.
7 lentelė. Neurologijos studijų programos ir psichiatrijos studijų programos pavadinimai
Eil. Nr.
Valstybė
Neurologija
(minimali studijų trukmė – 4 metai)
Psichiatrija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Neurologie
Psychiatrie, particulièrement de l'adulte /
Psychiatrie, meer bepaald in de volwassenpsychiatrie
2.
Bulgarija /
България
Нервни болести
Психиатрия
3.
Čekija /
Česko
Neurologie
Psychiatrie
4.
Danija / Danmark
Neurologi
Psykiatri
5.
Vokietija /
Deutschland
Neurologie
Psychiatrie und Psychotherapie
6.
Estija / Eesti
Neuroloogia
Psühhiaatria
7.
Graikija / Ελλάς
Νευρoλoγία
Ψυχιατρική
8.
Ispanija / España
Neurología
Psiquiatría
9.
Prancūzija / France
Neurologie
Psychiatrie
10.
Kroatija / Hrvatska
Neurologija
Psihijatrija
11.
Airija / Ireland
Neurology
Psychiatry
12.
Italija / Italia
Neurologia
Psichiatria
13.
Kipras / Κύπρος
Νευρολογία
Ψυχιατρική
14.
Latvija
Neiroloģija
Psihiatrija
15.
Lietuva
Neurologija
Psichiatrija
16.
Liuksemburgas /
Luxembourg
Neurologie
Psychiatrie
17.
Vengrija /
Magyarország
Neurológia
Pszichiátria
18.
Malta
Newroloġija
Psikjatrija
19.
Nyderlandai /
Nederland
Neurologie
Psychiatrie
20.
Austrija / Österreich
Neurologie
Psychiatrie und Psychotherapeutische Medizin
21.
Lenkija / Polska
Neurologia
Psychiatria
22.
Portugalija /
Portugal
Neurologia
Psiquiatria
23.
Rumunija /
România
Neurologie
Psihiatrie
24.
Slovėnija /
Slovenija
Nevrologija
Psihiatrija
25.
Slovakija /
Slovensko
Neurológia
Psychiatria
26.
Suomija / Suomi /
Finland
Neurologia / Neurologi
Psykiatria / Psykiatri
27.
Švedija / Sverige
Neurologi
Psykiatri
28.
Jungtinė Karalystė /
United Kingdom
Neurology (pastaba)
General psychiatry (pastaba)
Pastaba. Išduoti iki 2021 m. sausio 1 d.
8 lentelė. Radiologinės diagnostikos studijų programos ir radioterapijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Radiologinė diagnostika
(minimali studijų trukmė – 4 metai)
Radioterapija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
Radiodiagnostic /
Röntgendiagnose
Radiothérapie-oncologie / Radiotherapie-oncologie
2.
Bulgarija /
България
Образна диагностика
Лъчелечение
3.
Čekija /
Česko
Radiologie a zobrazovací metody
Radiační onkologie
4.
Danija / Danmark
Radiologi
Klinisk Onkologi
5.
Vokietija /
Deutschland
(Diagnostische) Radiologie
Strahlentherapie
6.
Estija / Eesti
Radioloogia
Onkoloogia
7.
Graikija / Ελλάς
Ακτιvoδιαγvωστική
Ακτιvoθεραπευτική – Ογκολογία
8.
Ispanija / España
Radiodiagnóstico
Oncología radioterápica
9.
Prancūzija / France
Radiodiagnostic et imagerie médicale
Radiologie et imagerie médicale (4 pastaba)
Oncologie option radiothérapie
10.
Kroatija / Hrvatska
Klinička radiologija
Onkologija i radioterapija
11.
Airija / Ireland
Radiology
Radiation oncology
12.
Italija / Italia
Radiodiagnostica
Radioterapia
13.
Kipras / Κύπρος
Ακτινολογία
Ακτινοθεραπευτική Ογκολογία
14.
Latvija
Diagnostiskā radioloģija
Terapeitiskā radioloģija
15.
Lietuva
Radiologija
Radioterapinė onkologija
16.
Liuksemburgas /
Luxembourg
Radiodiagnostic
Radiothérapie
17.
Vengrija /
Magyarország
Radiológia
Sugárterápia
18.
Malta
Radjoloġija
Onkoloġija u Radjoterapija
19.
Nyderlandai /
Nederland
Radiologie
Radiotherapie
20.
Austrija /
Österreich
Radiologie
Strahlentherapie – Radioonkologie
21.
Lenkija / Polska
Radiologia i diagnostyka obrazowa
Radioterapia onkologiczna
22.
Portugalija /
Portugal
Radiodiagnóstico
Radioterapia
Radioncologia
23.
Rumunija /
România
Radiologie-imagistică medicală
Radioterapie
24.
Slovėnija /
Slovenija
Radiologija
Radioterapija in onkologija
25.
Slovakija /
Slovensko
Rádiológia
Radiačná onkológia
26.
Suomija / Suomi /
Finland
Radiologia / Radiologi
Syöpätaudit / Cancersjukdomar
27.
Švedija / Sverige
Medicinsk radiologi
Radiologi (2 pastaba)
Tumörsjukdomar (allmän onkologi)
Onkologi (1 pastaba)
28.
Jungtinė Karalystė /
United Kingdom
Clinical radiology (3 pastaba)
Clinical oncology (3 pastaba)
Pastabos:
1. Nuo 2008 m. rugsėjo mėn.
2. Nuo 2015 m. gegužės mėn.
3. Išduoti iki 2021 m. sausio 1 d.
4. Nuo 2017–2018 m.
9 lentelė. Plastinės chirurgijos studijų programos ir klinikinės biologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Plastinė chirurgija
(minimali studijų trukmė – 5 metai)
Klinikinė biologija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
Chirurgie plastique, reconstructrice
et esthétique / Plastische, reconstructieve en esthetische heelkunde
Biologie clinique / Klinische biologie
2.
Bulgarija /
България
Пластично-възстановителна и естетична хирургия
Клинична лаборатория
3.
Čekija /
Česko
Plastická chirurgie
4.
Danija / Danmark
Plastikkirurgi
5.
Vokietija /
Deutschland
– Plastische (und Ästhetische)
Chirurgie
– Plastische und Ästhetische Chirurgie (1 pastaba)
Laboratoriumsmedizin (2 pastaba)
6.
Estija / Eesti
Plastika- ja rekonstruktiivkirurgia
Laborimeditsiin
7.
Graikija / Ελλάς
Πλαστική Χειρoυργική
Ιατρική βιοπαθολογία (5 pastaba)
8.
Ispanija / España
Cirugía plástica, estética y
reparadora
Análisis clínicos
9.
Prancūzija / France
Chirurgie plastique, reconstructrice
et esthétique
Biologie médicale
10.
Kroatija / Hrvatska
Plastična, rekonstrukcijska i estetska kirurgija
11.
Airija / Ireland
Plastic, reconstructive and aesthetic surgery
12.
Italija / Italia
Chirurgia plastica, ricostruttiva ed estetica
Patologia clinica
Patologia clinica e biochimica clinica (4 pastaba)
13.
Kipras / Κύπρος
Πλαστική Χειρουργική
14.
Latvija
Plastiskā ķirurģija
15.
Lietuva
Plastinė ir rekonstrukcinė chirurgija
Laboratorinė medicina
16.
Liuksemburgas /
Luxembourg
Chirurgie plastique
Biologie clinique
17.
Vengrija /
Magyarország
– Plasztikai (égési) sebészet
– Plasztikai és égés-sebészet (6 pastaba)
Orvosi laboratóriumi diagnosztika
18.
Malta
Kirurġija Plastika
19.
Nyderlandai /
Nederland
Plastische chirurgie
20.
Austrija / Österreich
Plastische, Ästhetische und Rekonstruktive Chirurgie
Plastische, Rekonstruktive und Ästhe tische Chirurgie (3 pastaba)
Medizinische Biologie
21.
Lenkija / Polska
Chirurgia plastyczna
Diagnostyka laboratoryjna
22.
Portugalija /
Portugal
Cirurgia plástica, estética e reconstrutiva
Patologia clínica
23.
Rumunija /
România
Chirurgie plastică, estetică şi microchirurgie reconstructivă
Medicină de laborator
24.
Slovėnija /
Slovenija
Plastična, rekonstrukcijska in
estetska kirurgija
25.
Slovakija /
Slovensko
Plastická chirurgia
Laboratórna medicína
26.
Suomija / Suomi /
Finland
Plastiikkakirurgia / Plastikkirurgi
27.
Šveicarija / Sverige
Plastikkirurgi
28.
Jungtinė Karalystė /
United Kingdom
Plastic surgery (7 pastaba)
Pastabos:
1. Nuo 2006 m.
2. Nuo 2012 m.
3. Nuo 2015 m. birželio mėn.
4. Nuo 2015 m. birželio mėn.
5. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1994 m. gruodžio 30 d.
6. Nuo 2012 m.
7. Išduoti iki 2021 m. sausio 1 d.
10 lentelė. Mikrobiologinės bakteriologijos studijų programos ir biochemijos studijų programos pavadinimai
Eil. Nr.
Valstybė
Mikrobiologinė bakteriologija
(minimali studijų trukmė – 4 metai)
Biochemija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
Microbiologie médicale / medische microbiologie (11 pastaba)
2.
Bulgarija /
България
Микробиология
Биохимия
3.
Čekija /
Česko
Lékařská mikrobiologie
Klinická biochemie
4.
Danija / Danmark
Klinisk mikrobiologi
Klinisk biokemi
5.
Vokietija /
Deutschland
– Mikrobiologie (Virologie) und Infektionsepidemiologie
– Mikrobiologie, Virologie und Infektionsepidemiologie (3 pastaba)
Laboratoriumsmedizin (1 pastaba)
6.
Estija / Eesti
7.
Graikija / Ελλάς
– Iατρική Βιoπαθoλoγία
– Μικρoβιoλoγία
Ιατρική βιοπαθολογία (6 pastaba)
8.
Ispanija / España
Microbiología y parasitología
Bioquímica clínica
9.
Prancūzija / France
10.
Kroatija / Hrvatska
Klinička mikrobiologija
11.
Airija / Ireland
Microbiology
Microbiology (clinical and laboratory) (12 pastaba)
Chemical pathology
12.
Italija / Italia
Microbiologia e virologia
Biochimica clinica (5 pastaba)
Biochimica (9 pastaba)
13.
Kipras / Κύπρος
Μικροβιολογία
14.
Latvija
Mikrobioloģija
15.
Lietuva
16.
Liuksemburgas /
Luxembourg
Microbiologie
Chimie biologique
17.
Vengrija /
Magyarország
Orvosi mikrobiológia
18.
Malta
Mikrobijoloġija / Batterjoloġija
Patoloġija Kimika
19.
Nyderlandai /
Nederland
Medische microbiologie
Klinische chemie (2 pastaba)
20.
Austrija / Österreich
– Hygiene und Mikrobiologie
– Klinische Mikrobiologie und Hygiene (4 pastaba)
– Klinische Mikrobiologie und Virologie (4 pastaba)
Medizinische und Chemische Labordiagnostik
21.
Lenkija / Polska
Mikrobiologia lekarska
22.
Portugalija /
Portugal
23.
Rumunija /
România
24.
Slovėnija /
Slovenija
Klinična mikrobiologija
Medicinska biokemija
25.
Slovakija /
Slovensko
Klinická mikrobiológia
Klinická biochémia
26.
Suomija / Suomi /
Finland
Kliininen mikrobiologia / Klinisk mikrobiologi
Kliininen kemia /
Klinisk kemi
27.
Švedija / Sverige
Klinisk bakteriologi
Klinisk mikrobiologi (7 pastaba)
Klinisk kemi
28.
Jungtinė Karalystė /
United Kingdom
Medical microbiology and virology (8 pastaba) (10 pastaba)
Chemical pathology (10 pastaba)
Pastabos:
1. Iki 2012 m.
2. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2000 m. balandžio 4 d.
3. Nuo 2006 m. gegužės mėn.
4. Nuo 2015 m. birželio mėn.
5. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2015 m. birželio 3 d.
6. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1994 m. gruodžio 30 d.
7. Nuo 2015 m. gegužės mėn.
8. Iki 2018 m. spalio 11 d.
9. Nuo 2015 m. birželio 3 d.
10. Išduoti iki 2021 m. sausio 1 d.
11. Nuo 2020–2021 m.
12. Nuo 2020–2021 m.
11 lentelė. Imunologijos studijų programos ir krūtinės chirurgijos studijų programos pavadinimai
Eil. Nr.
Valstybė
Imunologija
(minimali studijų trukmė – 4 metai)
Krūtinės chirurgija
(minimali studijų trukmė – 5 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Chirurgie thoracique / Heelkunde op de
thorax (1 pastaba)
2.
Bulgarija /
България
Клинична имунология
Гръдна хирургия Кардиохирургия
3.
Čekija /
Česko
Alergologie a klinická imunologie
Hrudní chirurgie
4.
Danija / Danmark
Klinisk immunologi
Thoraxkirurgi
5.
Vokietija /
Deutschland
Thoraxchirurgie
6.
Estija / Eesti
Torakaalkirurgia
7.
Graikija / Ελλάς
Χειρουργική Θώρακος (8 pastaba)
Χειρουργική Θώρακος- Καρδιάς/ Κατεύθυνση: Θωρακοχειρουργική (9 pastaba)
8.
Ispanija / España
Immunología
Cirugía torácica
9.
Prancūzija / France
Médecine interne et immunologie clinique (6 pastaba)
Chirurgie thoracique et cardiovasculaire
10.
Kroatija / Hrvatska
Alergologija i klinička imunologija
Specijalist kardiotorakalna kirurgija (4 pastaba)
11.
Airija / Ireland
Immunology (clinical and laboratory)
Cardiothoracic surgery
12.
Italija / Italia
– Chirurgia toracica
13.
Kipras / Κύπρος
Ανοσολογία
Χειρουργική Θώρακος
14.
Latvija
Imunoloģija
Torakālā ķirurģija
Sirds ķirurgs
15.
Lietuva
Krūtinės chirurgija
16.
Liuksemburgas /
Luxembourg
Immunologie
Chirurgie thoracique
17.
Vengrija /
Magyarország
Allergológia és klinikai immunológia
Mellkassebészet
18.
Malta
Immunoloġija
Kirurġija Kardjo-Toraċika
19.
Nyderlandai /
Nederland
Cardio-thoracale chirurgie
20.
Austrija / Österreich
– Immunologie
– Klinische Immunologie (2 pastaba)
Thoraxchirurgie
21.
Lenkija / Polska
Immunologia kliniczna
Chirurgia klatki piersiowej
22.
Portugalija /
Portugal
Cirurgia cardiotorácica
Cirurgia Torácica (7 pastaba)
23.
Rumunija /
România
Chirurgie toracică
24.
Slovėnija /
Slovenija
Torakalna kirurgija
25.
Slovakija /
Slovensko
Klinická imunológia a
alergológia
Hrudníková chirurgia
26.
Suomija / Suomi /
Finland
Sydän-ja rintaelinkirurgia / Hjärt- och thoraxkirurgi
27.
Švedija / Sverige
Klinisk immunologi (3 pastaba)
Thoraxkirurgi
28.
Jungtinė Karalystė /
United Kingdom
Immunology (5 pastaba)
Cardo-thoracic surgery (5 pastaba)
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1983 m. sausio 1 d.
2. Nuo 2015 m. birželio mėn.
3. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2017 m. birželio 14 d.
4. Nuo 2011 m. rugsėjo mėn.
5. Išduoti iki 2021 m. sausio 1 d.
6. Nuo 2017–2018 m.
7. Nuo 2010 m.
8. Iki 2024 m.
9. Nuo 2024 m.
12 lentelė. Vaikų chirurgijos studijų programos ir kraujagyslių chirurgijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Vaikų chirurgija
(minimali studijų trukmė – 5 metai)
Kraujagyslių chirurgija
(minimali studijų trukmė – 5 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Chirurgie des vaisseaux /
Bloedvatenheelkunde (1 pastaba)
2.
Bulgarija /
България
Детска хирургия
Съдова хирургия
3.
Čekija /
Česko
Dětská chirurgie
Cévní chirurgie
4.
Danija /
Danmark
Karkirurgi
5.
Vokietija /
Deutschland
Kinderchirurgie
Gefäßchirurgie
6.
Estija / Eesti
Lastekirurgia
Kardiovaskulaarkirurgia
7.
Graikija /
Ελλάς
Χειρoυργική Παίδωv
Αγγειoχειρoυργική
8.
Ispanija /
España
Cirugía pediátrica
Angiología y cirugía vascular
9.
Prancūzija /
France
Chirurgie infantile
Chirurgie pédiatrique (4 pastaba)
Chirurgie vasculaire
10.
Kroatija /
Hrvatska
Dječja kirurgija
Vaskularna kirurgija
11.
Airija / Ireland
Paediatric surgery
Vascular surgery (2 pastaba)
12.
Italija / Italia
Chirurgia pediatrica
Chirurgia vascolare
13.
Kipras /
Κύπρος
Χειρουργική Παίδων
Χειρουργική Αγγείων
14.
Latvija
Bērnu ķirurģija
Asinsvadu ķirurģija
15.
Lietuva
Vaikų chirurgija
Kraujagyslių chirurgija
16.
Liuksemburgas / Luxembourg
Chirurgie pédiatrique
Chirurgie vasculaire
17.
Vengrija /
Magyarország
Gyermeksebészet
Érsebészet
18.
Malta
Kirurgija Pedjatrika
Kirurġija Vaskolari
19.
Nyderlandai /
Nederland
20.
Austrija /
Österreich
Kinder- und Jugendchirurgie
Allgemeinchirurgie und Gefäßchirurgie
21.
Lenkija /
Polska
Chirurgia dziecięca
Chirurgia naczyniowa
22.
Portugalija / Portugal
Cirurgia pediátrica
Angologia / Cirurgia vascular
23.
Rumunija /
România
Chirurgie pediatrică
Chirurgie vasculară
24.
Slovėnija /
Slovenija
Otroška kirurgija
Kardiovaskularna kirurgija
25.
Slovakija /
Slovensko
Detská chirurgia
Cievna chirurgia
26.
Suomija /
Suomi / Finland
Lastenkirurgia / Barnkirurgi
Verisuonikirurgia / Kärlkirurgi
27.
Švedija /
Sverige
Barn-och ungdomskirurgi
Kärlkirurgi
28.
Jungtinė Karalystė /
United Kingdom
Paediatric surgery (3 pastaba)
Vascular surgery (3 pastaba)
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1983 m. sausio 1 d.
2. Nuo 2017 m. birželio mėn.
3. Išduoti iki 2021 m. sausio 1 d.
4. Nuo 2017–2018 m.
13 lentelė. Kardiologijos studijų programos ir gastroenterologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Kardiologija
(minimali studijų trukmė – 4 metai)
Gastroenterologija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Cardiologie
Gastro-entérologie /
Gastro-enterologie
2.
Bulgarija /
България
Кардиология
Гастроентерология
3.
Čekija /
Česko
Kardiologie
Gastroenterologie
4.
Danija / Danmark
Intern medicin: kardiologi
Intern medicin: gastroenterology og hepatologi
5.
Vokietija /
Deutschland
– Innere Medizin und Schwerpunkt Kardiologie
– Innere Medizin und Kardiologie (1 pastaba)
– Innere Medizin und Schwerpunkt Gastroenterologie
– Innere Medizin und Gastroenterologie (1 pastaba)
6.
Estija / Eesti
Kardioloogia
Gastroenteroloogia
7.
Graikija / Ελλάς
Καρδιoλoγία
Γαστρεvτερoλoγία
8.
Ispanija / España
Cardiología
Aparato digestivo
9.
Prancūzija / France
Cardiologie et maladies vasculaires
Médecine cardio-vasculaire (4 pastaba)
Gastro-entérologie et hépatologie (5 pastaba)
Hépato-gastro-entérologie (6 pastaba)
10.
Kroatija / Hrvatska
Kardiologija
Gastroenterologija
11.
Airija / Ireland
Cardiology
Gastro-enterology
12.
Italija / Italia
Malattie dell’apparato cardiovascolare
Gastroenterologia
Malattie dell’apparato digerente (2 pastaba)
13.
Kipras / Κύπρος
Καρδιολογία
Γαστρεντερολογία
14.
Latvija
Kardioloģija
Gastroenteroloģija
15.
Lietuva
Kardiologija
Gastroenterologija
16.
Liuksemburgas /
Luxembourg
Cardiologie et angiologie
Gastro-enterologie
17.
Vengrija /
Magyarország
Kardiológia
Gasztroenterológia
18.
Malta
Kardjoloġija
Gastroenteroloġija
19.
Nyderlandai /
Nederland
Cardiologie
Maag-darm-leverziekten
20.
Austrija / Österreich
Innere Medizin und Kardiologie
Innere Medizin und Gastroenterologie und Hepatologie
21.
Lenkija / Polska
Kardiologia
Gastrenterologia
22.
Portugalija / Portugal
Cardiologia
Gastrenterologia
23.
Rumunija /
România
Cardiologie
Gastroenterologie
24.
Slovėnija /
Slovenija
Kardiologija in vaskularna medicina
Gastroenterologija
25.
Slovakija /
Slovensko
Kardiológia
Gastroenterológia
26.
Suomija /
Suomi / Finland
Kardiologia / Kardiologi
Gastroenterologia /
Gastroenterologi
27.
Švedija / Sverige
Kardiologi
Medicinsk gastroenterologi och
hepatologi
28.
Jungtinė Karalystė /
United Kingdom
Cardiology (3 pastaba)
Gastroenterology (3 pastaba)
Pastabos:
1. Nuo 2009 m. spalio mėn.
2. Nuo 2015 m. birželio mėn.
3. Išduoti iki 2021 m. sausio 1 d.
4. Nuo 2017–2018 m.
5. Iki 2017 m. balandžio 20 d.
6. Nuo 2017 m. balandžio 21 d.
14 lentelė. Reumatologijos studijų programos ir bendrosios hematologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Reumatologija
(minimali studijų trukmė – 4 metai)
Bendroji hematologija
(minimali studijų trukmė – 3 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Rhumathologie / reumatologie
2.
Bulgarija /
България
Ревматология
Клинична хематология
3.
Čekija /
Česko
Revmatologie
Hematologie a transfúzní lékařství
4.
Danija / Danmark
Intern medicin: reumatologi
Intern medicin: hæmatologi
5.
Vokietija /
Deutschland
– Innere Medizin und Schwerpunkt Rheumatologie
– Innere Medizin und Rheumatologie (1 pastaba)
– Innere Medizin und Schwerpunkt Hämatologie und Onkologie
– Innere Medizin und Hämatologie und Onkologie (1 pastaba)
6.
Estija / Eesti
Reumatoloogia
Hematoloogia
7.
Graikija / Ελλάς
Ρευµατoλoγία
Αιµατoλoγία
8.
Ispanija / España
Reumatología
Hematología y hemoterapia
9.
Prancūzija / France
Rhumatologie
Hématologie (2 pastaba)
10.
Kroatija / Hrvatska
Reumatologija
Hematologija
11.
Airija / Ireland
Rheumatology
Haematology (clinical and laboratory)
12.
Italija / Italia
Reumatologia
Ematologia
13.
Kipras / Κύπρος
Ρευµατολογία
Αιµατολογία
14.
Latvija
Reimatoloģija
Hematoloģija
15.
Lietuva
Reumatologija
Hematologija
16.
Liuksemburgas /
Luxembourg
Rhumatologie
Hématologie
17.
Vengrija /
Magyarország
Reumatológia
Haematológia
18.
Malta
Rewmatoloġija
Ematoloġija
19.
Nyderlandai /
Nederland
Reumatologie
20.
Austrija / Österreich
Innere Medizin und Rheumatologie
Innere Medizin und Hämatologie und internistische Onkologie
21.
Lenkija / Polska
Reumatologia
Hematologia
22.
Portugalija /
Portugal
Reumatologia
Imuno-hemoterapia
Hematologia Clínica (4 pastaba)
23.
Rumunija /
România
Reumatologie
Hematologie
24.
Slovėnija /
Slovenija
Revmatologija
Hematologija
25.
SSlovakija /
SSlovensko
Reumatológia
Hematológia a transfúziológia
26.
Suomija /
Suomi / Finland
Reumatologia / Reumatologi
Kliininen hematologia /
Klinisk hematologi
27.
Švedija / Sverige
Reumatologi
Hematologi
28.
Jungtinė Karalystė /
United Kingdom
Rheumatology (3 pastaba)
Haematology (3 pastaba)
Pastabos:
1. Nuo 2009 m. spalio mėn.
2. Nuo 2017 m.
3. Išduoti iki 2021 m. sausio 1 d.
4. Nuo 2020–2021 m.
15 lentelė. Endokrinologijos studijų programos ir fizinės medicinos ir reabilitacijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Endokrinologija
(minimali studijų trukmė – 3 metai)
Fizinė medicina ir reabilitacija
(minimali studijų trukmė – 3 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
Médecine physique et réadaptation / Fysische geneeskunde en
revalidatie
2.
Bulgarija /
България
Ендокринология и болести на обмяната
Физикална и рехабилитационна медицина
3.
Čekija /
Česko
Diabelotologie a endokrinologie (10 pastaba)
Endokrinologie a diabetologie (11 pastaba)
Rehabilitační a fyzikální medicína
4.
Danija / Danmark
Intern medicin: endokrinologi
5.
Vokietija /
Deutschland
– Innere Medizin und Schwerpunkt Endokrinologie und Diabetologie
– Innere Medizin und Endokrinologie und Diabetologie (1 pastaba)
Physikalische und Rehabilitative Medizin
6.
Estija / Eesti
Endokrinoloogia
Taastusravi ja füsiaatria
7.
Graikija / Ελλάς
Εvδoκριvoλoγία
Φυσική Iατρική και Απoκατάσταση
8.
Ispanija / España
Endocrinología y nutrición
Medicina física y rehabilitación
9.
Prancūzija / France
Endocrinologie-diabète-
maladies métaboliques
Endocrinologie-diabétologie-nutrition (9 pastaba)
Médecine physique et de réadaptation
10.
Kroatija / Hrvatska
Endokrinologija i dijabetologija
Fizikalna medicina i rehabilitacija
11.
Airija / Ireland
Endocrinology and diabetes mellitus
12.
Italija / Italia
Endocrinologia e malattie del ricambio
Endocrinologia e malattie del metabolismo (2 pastaba)
Medicina fisica e riabilitazione
Medicina fisica e riabilitativa (2 pastaba)
13.
Kipras / Κύπρος
Ενδοκρινολογία
Φυσική Ιατρική και Αποκατάσταση
14.
Latvija
Endokrinoloģija
Rehabilitoloģija Fiziskā rehabilitācija
Fizikālā medicīna
15.
Lietuva
Endokrinologija
Fizinė medicina ir reabilitacija
16.
Liuksemburgas /
Luxembourg
Endocrinologie, maladies du métabolisme et de la nutrition
Rééducation et réadaptation fonctionnelles
17.
Vengrija /
Magyarország
– Endokrinológia
– Endokrinológia és anyagcsere- betegségek (4 pastaba)
– Fizikális medicina és rehabilitációs orvoslás
– Rehabilitációs medicina (5 pastaba)
18.
Malta
Endokrinoloġija u Dijabete
Mediċina ta’ Rijabilitazzjoni (6 pastaba)
19.
Nyderlandai /
Nederland
Revalidatiegeneeskunde
20.
Austrija / Österreich
Innere Medizin und Endokrinologie und Diabetologie
Physikalische Medizin und Allgemeine Rehabilitation
21.
Lenkija / Polska
Endokrynologia
Rehabilitacja medyczna
22.
Portugalija /
Portugal
Endocrinologia / Nutrição
Medicina física e de reabilitação
23.
Rumunija /
România
Endocrinologie
Reabilitare Medicală
Medicină Fizică și de Reabilitare (8 pastaba)
24.
Slovėnija /
Slovenija
Fizikalna in rehabilitacijska medicina
25.
Slovakija /
Slovensko
Endokrinológia
Fyziatria, balneológia a liečebná rehabilitácia
26.
Suomija /
Suomi / Finland
Endokrinologia / Endokrinologi
Fysiatria / Fysiatri
27.
Švedija / Sverige
Endokrina sjukdomar
Endokrinologi och diabetologi (3 pastaba)
Rehabiliteringsmedicin
28.
Jungtinė Karalystė /
United Kingdom
Endocrinology and diabetes mellitus (7 pastaba)
Pastabos:
1. Nuo 2009 m. spalio mėn.
2. Nuo 2015 m. vasario mėn.
3. Nuo 2008 m. rugsėjo mėn.
4. Nuo 2012 m.
5. Nuo 2016 m.
6. Nuo 2011 m.
7. Išduoti iki 2021 m. sausio 1 d.
8. Nuo 2017 m.
9. Nuo 2017–2018 m.
10. Iki 2013 m. spalio 1 d.
11. Nuo 2013 m. spalio 2 d.
16 lentelė. Neuropsichiatrijos studijų programos ir dermatovenerologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Neuropsichiatrija
(minimali studijų trukmė – 5 metai)
Dermatovenerologija
(minimali studijų trukmė – 3 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Neuropsychiatrie (1 pastaba)
Dermato-vénéréologie / Dermato-venerologie
2.
Bulgarija /
България
Кожни и венерически болести
3.
Čekija /
Česko
Dermatovenerologie
4.
Danija / Danmark
Dermato-venerologi
5.
Vokietija /
Deutschland
Nervenheilkunde (Neurologie und Psychiatrie)
Haut- und Geschlechtskrankheiten
6.
Estija / Eesti
Dermatoveneroloogia
7.
Graikija / Ελλάς
Νευρoλoγία – Ψυχιατρική
∆ερµατoλoγία – Αφρoδισιoλoγία
8.
Ispanija / España
Dermatología médico-quirúrgica y venereología
9.
Prancūzija /
France
Neuropsychiatrie (2 pastaba)
Dermatologie et vénéréologie
10.
Kroatija / Hrvatska
Dermatologija i venerologija
11.
Airija / Ireland
12.
Italija / Italia
Neuropsichiatria (3 pastaba)
Dermatologia e venerologia
13.
Kipras / Κύπρος
Νευρολογία – Ψυχιατρική
∆ερµατολογία – Αφροδισιολογία
14.
Latvija
Dermatoloģija un veneroloģija
15.
Lietuva
Dermatovenerologija
16.
Liuksemburgas /
Luxembourg
Neuropsychiatrie (4 pastaba)
Dermato-vénéréologie
17.
Vengrija /
Magyarország
Bőrgyógyászat
18.
Malta
Dermato-venerejoloġija
19.
Nyderlandai /
Nederland
Zenuw – en zielsziekten
(5 pastaba)
Dermatologie en venerologie
20.
Austrija /
Österreich
Neurologie und Psychiatrie
(6 pastaba)
Haut- und Geschlechtskrankheiten
21.
Lenkija / Polska
Dermatologia i wenerologia
22.
Portugalija /
Portugal
Dermatovenereologia
23.
Rumunija /
România
Dermatovenerologie
24.
Slovėnija /
Slovenija
Dermatovenerologija
25.
Slovakija /
Slovensko
Neuropsychiatria
Dermatovenerológia
26.
Suomija /
Suomi / Finland
Ihotaudit ja allergologia /
Hudsjukdomar och allergologi
27.
Švedija / Sverige
Hud- och könssjukdomar
28.
Jungtinė Karalystė /
United Kingdom
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1987 m. rugpjūčio 1 d., išskyrus asmenims, pradėjusiems studijuoti iki tos datos.
2. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1971 m. gruodžio 31 d.
3. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1999 m. spalio 31 d.
4. Baigus studijas, prasidėjusias po 1982 m. kovo 5 d., kvalifikacijos įrodymai nebeišduodami.
5. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1984 m. liepos 9 d.
6. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2004 m. kovo 31 d.
17 lentelė. Radiologijos studijų programos ir vaikų psichiatrijos studijų programos pavadinimai
Eil. Nr.
Valstybė
Radiologija
(minimali studijų trukmė – 4 metai)
Vaikų psichiatrija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Psychiatrie, particulièrement en psychiatrie infanto-juvénile / Psychiatrie, meer bepaald in de kinder- en jeugdpsychiatrie
2.
Bulgarija /
България
Радиобиология
Детска психиатрия
3.
Čekija /
Česko
Dětská a dorostová psychiatrie
4.
Danija / Danmark
Børne- og ungdomspsykiatri
5.
Vokietija /
Deutschland
Radiologie
Kinder- und Jugendpsychiatrie und –psychotherapie
6.
Estija / Eesti
7.
Graikija / Ελλάς
Ακτιvoλoγία – Ραδιoλoγία
Παιδoψυχιατρική
8.
Ispanija / España
Electroradiología (1 pastaba)
Psiquiatría Infantil y de la Adolescencia (10 pastaba)
9.
Prancūzija /
France
Electro-radiologie (2 pastaba)
Pédopsychiatrie (7 pastaba)
10.
Kroatija /
Hrvatska
Klinička radiologija
Dječja i adolescentna psihijatrija
11.
Airija / Ireland
Child and adolescent psychiatry
12.
Italija / Italia
Radiologia (3 pastaba)
Neuropsichiatria infantile
13.
Kipras / Κύπρος
Παιδοψυχιατρική
14.
Latvija
Bērnu psihiatrija
15.
Lietuva
Vaikų ir paauglių psichiatrija
16.
Liuksemburgas /
Luxembourg
Électroradiologie (4 pastaba)
Psychiatrie infantile
17.
Vengrija /
Magyarország
Radiológia
Gyermek-és ifjúsági pszichiátria
18.
Malta
19.
Nyderlandai /
Nederland
Radiologie (5 pastaba)
20.
Austrija /
Österreich
Radiologie (6 pastaba)
– Kinder- und Jugendpsychiatrie
– Kinder- und Jugendpsychiatrie und Psychotherapeutische Medizin
(8 pastaba)
21.
Lenkija / Polska
Psychiatria dzieci i młodzieży
22.
Portugalija /
Portugal
Radiologia
Psiquiatria da infância e da adolescência
23.
Rumunija /
România
Psihiatrie pediatrică
24.
Slovėnija /
Slovenija
Radiologija
Otroška in mladostniška psihiatrija
25.
Slovakija /
Slovensko
Detská psychiatria
26.
Suomija /
Suomi / Finland
Lastenpsykiatria / Barnpsykiatri
27.
Švedija / Sverige
Barn- och ungdomspsykiatri
28.
Jungtinė Karalystė /
United Kingdom
Child and adolescent psychiatry
(9 pastaba)
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1984 m. vasario 1 d.
2. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1971 m. gruodžio 3 d.
3. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1993 m. spalio 31 d.
4. Baigus studijas, prasidėjusias po 1982 m. kovo 5 d., kvalifikacijos įrodymai nebeišduodami.
5. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1984 m. liepos 8 d.
6. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2004 m. kovo 31 d.
7. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1991 m. sausio 1 d.
8. Nuo 2015 m. birželio mėn.
9. Išduoti iki 2021 m. sausio 1 d.
10. Nuo 2022–2023 m.
18 lentelė. Geriatrijos studijų programos ir inkstų ligų studijų programos pavadinimai
Eil.
Nr.
Valstybė
Geriatrija
(minimali studijų trukmė – 4 metai)
Inkstų ligos
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
Gériatrie / Geriatrie (4 pastaba)
2.
Bulgarija /
България
Гериатрична медицина
Нефрология
3.
Čekija /
Česko
Geriatrie
Nefrologie
4.
Danija / Danmark
Intern medicin: geriatric
Intern medicin: nefrologi
5.
Vokietija /
Deutschland
– Innere Medizin und Schwerpunkt Nephrologie
– Innere Medizin und Nephrologie
(1 pastaba)
6.
Estija / Eesti
Nefroloogia
7.
Graikija / Ελλάς
Νεφρoλoγία
8.
Ispanija / España
Geriatría
Nefrología
9.
Prancūzija / France
Gériatrie (3 pastaba)
Néphrologie
10.
Kroatija / Hrvatska
Gerijatrija
Nefrologija
11.
Airija / Ireland
Geriatric medicine
Nephrology
12.
Italija / Italia
Geriatria
Nefrologia
13.
Kipras / Κύπρος
Γηριατρική
Νεφρολογία
14.
Latvija
Geriatrs (6 pastaba)
Nefroloģija
15.
Lietuva
Geriatrija
Nefrologija
16.
Liuksemburgas /
Luxembourg
Gériatrie
Néphrologie
17.
Vengrija /
Magyarország
Geriátria
Nefrológia
18.
Malta
Ġerjatrija
Nefroloġija
19.
Nyderlandai /
Nederland
Klinische geriatrie
20.
Austrija / Österreich
Innere Medizin und Nephrologie
21.
Lenkija / Polska
Geriatria
Nefrologia
22.
Portugalija /
Portugal
Nefrologia
23.
Rumunija /
România
Geriatrie şi gerontologie
Nefrologie
24.
Slovėnija /
Slovenija
Nefrologija
25.
Slovakija /
Slovensko
Geriatria
Nefrológia
26.
Suomija /
Suomi / Finland
Geriatria / Geriatri
Nefrologia / Nefrologi
27.
Švedija / Sverige
Geriatrik
Medicinska njursjukdomar (nefrologi)
Njurmedicin (2 pastaba)
28.
Jungtinė Karalystė /
United Kingdom
Geriatric medicine (5 pastaba)
Renal medicine (5 pastaba)
Pastabos:
1. Nuo 2009 m. spalio mėn.
2. Nuo 2015 m. gegužės mėn.
3. Nuo 2017 m.
4. Nuo 2005 m.
5. Išduoti iki 2021 m. sausio 1 d.
6. Nuo 2010–2011 m.
19 lentelė. Užkrečiamųjų ligų studijų programos ir socialinės medicinos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Užkrečiamosios ligos
(minimali studijų trukmė – 4 metai)
Socialinė medicina
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Infectiologie clinique / klinische infectiologie (7 pastaba)
2.
Bulgarija /
България
Инфекциозни болести
Социална медицина и здравен мениджмънт комунална хигиена
3.
Čekija /
Česko
Infekční lékařství
Hygiena a epidemiologie
4.
Danija / Danmark
Intern medicin: infektionsmedicin
Samfundsmedicin
5.
Vokietija /
Deutschland
Öffentliches Gesundheitswesen
6.
Estija / Eesti
Infektsioonhaigused
7.
Graikija / Ελλάς
Κοινωνική Iατρική
8.
Ispanija / España
Medicina preventiva y salud pública
9.
Prancūzija / France
Maladies infectieuses et tropicales (4 pastaba)
Santé publique et médecine sociale
Santé publique (6 pastaba)
10.
Kroatija / Hrvatska
Infektologija
Javnozdravstvena medicina
11.
Airija / Ireland
Infectious diseases
Public health medicine
12.
Italija / Italia
Malattie infettive
Malattie infettive e tropicali
(2 pastaba)
Igiene e medicina preventiva
13.
Kipras / Κύπρος
Λοιµώδη Νοσήµατα (3 pastaba)
– Υγειονολογία
– Κοινοτική Ιατρική
14.
Latvija
Infektoloģija
15.
Lietuva
Infektologija
Infekcinės ligos
16.
Liuksemburgas /
Luxembourg
Maladies contagieuses
Santé publique
17.
Vengrija /
Magyarország
Infektológia
Megelőző orvostan és népegészségtan
18.
Malta
Mard Infettiv
Saħħa Pubblika
19.
Nyderlandai /
Nederland
Maatschappij en gezondheid
20.
Austrija / Österreich
Innere Medizin und Infektiologie
– Sozialmedizin
– Public Health (1 pastaba)
21.
Lenkija / Polska
Choroby zakaźne
Zdrowie publiczne, epidemiologia
22.
Portugalija /
Portugal
Doenças infecciosas
Saúde pública
23.
Rumunija /
România
Boli infecţioase
Sănătate publică şi management
24.
Slovėnija /
Slovenija
Infektologija
Javno zdravje
25.
Slovakija /
Slovensko
Infektológia
Verejné zdravotníctvo
26.
Suomija /
Suomi / Finland
Infektiosairaudet / Infektionssjukdomar
Terveydenhuolto / Hälsovård
27.
Švedija / Sverige
Infektionssjukdomar
Socialmedicin
28.
Jungtinė Karalystė /
United Kingdom
Infectious diseases (5 pastaba)
Public health medicine (5 pastaba)
Pastabos:
1. Nuo 2015 m. birželio mėn.
2. Nuo 2015 m. vasario mėn.
3. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2016 m. gruodžio 8 d.
4. Nuo 2017 m.
5. Išduoti iki 2021m. sausio 1 d.
6. Nuo 2017–2018 m.
7. Nuo 2020–2021 m.
20 lentelė. Farmakologijos studijų programos ir darbo medicinos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Farmakologija
(minimali studijų trukmė – 4 metai)
Darbo medicina
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Klinische farmacologie en farmaceutische geneeskunde / Pharmacologie clinique et médecine pharmaceutique / Klinische Pharmakologie und pharmazeutische Medizin (10 pastaba […]
Médecine du travail / Arbeidsgeneeskunde
2.
Bulgarija /
България
Клинична фармакология и терапия Фармакология
Трудова медицина
3.
Čekija /
Česko
Klinická farmakologie
Pracovní lékařství
4.
Danija / Danmark
Klinisk farmakologi
Arbejdsmedicin
5.
Vokietija /
Deutschland
Pharmakologie und Toxikologie
Arbeitsmedizin
6.
Estija / Eesti
7.
Graikija / Ελλάς
Iατρική της Εργασίας
8.
Ispanija / España
Farmacología clínica
Medicina del trabajo (5 pastaba)
9.
Prancūzija / France
Médecine du travail (7 pastaba)
Médecine et santé au travail
(8 pastaba)
10.
Kroatija / Hrvatska
Klinička farmakologija s toksikologijom
Medicina rada i športa
11.
Airija / Ireland
Clinical pharmacology and therapeutics
Pharmaceutical Medicine
(4 pastaba)
Occupational medicine
12.
Italija / Italia
Farmacologia
Farmacologia e tossicologia clinica (2 pastaba)
Medicina del lavoro
13.
Kipras / Κύπρος
Ιατρική της Εργασίας
14.
Latvija
Arodslimības
15.
Lietuva
Klinikinė farmakologija
(9 pastaba)
Darbo medicina
16.
Liuksemburgas /
Luxembourg
Médecine du travail
17.
Vengrija /
Magyarország
Klinikai farmakológia
Foglalkozás-orvostan (üzemorvostan)
18.
Malta
Farmakoloġija Klinika
u t-Terapewtika
Mediċina Okkupazzjonali
19.
Nyderlandai /
Nederland
– Arbeid en gezondheid, bedrijfsgeneeskunde
– Arbeid en gezondheid, verzekeringsgeneeskunde
20.
Austrija / Österreich
Pharmakologie und Toxikologie
– Arbeitsmedizin
– Arbeitsmedizin und angewandte Physiologie (1 pastaba)
21.
Lenkija / Polska
Farmakologia kliniczna
Medycyna pracy
22.
Portugalija /
Portugal
Medicina do trabalho
23.
Rumunija /
România
Farmacologie clinică
Medicina muncii
24.
Slovėnija /
Slovenija
Medicina dela, prometa in športa
25.
Slovakija /
Slovensko
Klinická farmakológia
Pracovné lekárstvo
26.
Suomija /
Suomi / Finland
Kliininen farmakologia ja lääkehoito / Klinisk farmakologi och läkemedelsbehandling
Työterveyshuolto / Företagshälsovård
27.
Švedija / Sverige
Klinisk farmakologi
Yrkes- och miljömedicin
Arbets- och miljömedicin (3 pastaba)
28.
Jungtinė Karalystė /
United Kingdom
Clinical pharmacology and therapeutics (6 pastaba)
Occupational medicine (6 pastaba)
Pastabos:
1. Nuo 2015 m. birželio mėn.
2. Nuo 2015 m. vasario mėn.
3. Nuo 2008 m. rugsėjo mėn.
4. Nuo 2017 m. liepos mėn.
5. Nuo 2009 m. gegužės mėn.
6. Išduoti iki 2021 m. sausio 1 d.
7. Iki 2017 m. balandžio 20 d.
8. Nuo 2017 m. balandžio 21 d.
9. Nuo 2016–2017 m.
10. Nuo 2023 m.
21 lentelė. Alergologijos studijų programos ir branduolinės medicinos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Alergologija
(minimali studijų trukmė – 3 metai)
Branduolinė medicina
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Médecine nucléaire / Nucleaire geneeskunde
2.
Bulgarija /
България
Клинична алергология
Нуклеарна медицина
3.
Čekija /
Česko
Alergologie a klinická
imunologie
Nukleární medicína
4.
Danija / Danmark
Klinisk fysiologi og nuklearmedicin
5.
Vokietija /
Deutschland
Nuklearmedizin
6.
Estija / Eesti
7.
Graikija / Ελλάς
Αλλεργιoλoγία
Πυρηvική Iατρική
8.
Ispanija / España
Alergología
Medicina nuclear
9.
Prancūzija / France
Allergologie (4 pastaba)
Médecine nucléaire
10.
Kroatija / Hrvatska
Alergologija i klinička imunologija
Nuklearna medicina
11.
Airija / Ireland
12.
Italija / Italia
Allergologia ed immunologia clinica
Medicina nucleare
13.
Kipras / Κύπρος
Αλλεργιολογία
Πυρηνική Ιατρική
14.
Latvija
Alergoloģija
15.
Lietuva
Alergologija ir klinikinė imunologija
16.
Liuksemburgas /
Luxembourg
Médecine nucléaire
17.
Vengrija /
Magyarország
Allergológia és klinikai immunológia
Nukleáris medicina
18.
Malta
Mediċina Nukleari
19.
Nyderlandai / Nederland
Allergologie (1 pastaba)
Nucleaire geneeskunde
20.
Austrija /
Österreich
Nuklearmedizin
21.
Lenkija / Polska
Alergologia
Medycyna nuklearna
22.
Portugalija /
Portugal
Imuno-alergologia
Medicina nuclear
23.
Rumunija /
România
Alergologie şi imunologie clinică
Medicină nucleară
24.
Slovėnija /
Slovenija
Alergologije in klinične imunologije (odrasli) (3 pastaba)
Nuklearna medicina
25.
Slovakija /
Slovensko
Klinická imunológia a alergológia
Nukleárna medicína
26.
Suomija /
Suomi / Finland
Kliininen fysiologia ja isotooppilääketiede / Klinisk fysiologi och nukleärmedicin
27.
Švedija / Sverige
Allergisjukdomar (6 pastaba)
Allergologi (7 pastaba)
Nukleärmedicin
Nuklearmedicin (2 pastaba)
28.
Jungtinė Karalystė /
United Kingdom
Nuclear medicine (5 pastaba)
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1996 m. rugpjūčio 12 d.
2. Nuo 2008 m. rugsėjo mėn.
3. Nuo 2018 m.
4. Nuo 2017 m.
5. Išduoti iki 2021 m. sausio 1 d.
6. Iki 2008 m.
7. Nuo 2008 m.
22 lentelė. Veido žandikaulių chirurgijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Veido žandikaulių chirurgija (pagrindinės medicinos studijos)
(minimali studijų trukmė – 5 metai)
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
2.
Bulgarija /
България
Лицево-челюстна хирургия
3.
Čekija /
Česko
Maxilofaciální chirurgie
4.
Danija / Danmark
5.
Vokietija /
Deutschland
6.
Estija / Eesti
7.
Graikija / Ελλάς
8.
Ispanija / España
Cirugía oral y maxilofacial
9.
Prancūzija / France
Chirurgie maxillo-faciale et stomatologie
Chirurgie maxillo-faciale (3 pastaba)
10.
Kroatija / Hrvatska
Maksilofacijalna kirurgija
11.
Airija / Ireland
12.
Italija / Italia
Chirurgia maxillo-facciale
13.
Kipras / Κύπρος
14.
Latvija
15.
Lietuva
Veido ir žandikaulių chirurgija
16.
Liuksemburgas /
Luxembourg
Chirurgie maxillo-faciale
17.
Vengrija /
Magyarország
Szájsebészet (1 pastaba)
18.
Malta
19.
Nyderlandai /
Nederland
20.
Austrija / Österreich
Mund- Kiefer- und Gesichtschirurgie (2 pastaba)
21.
Lenkija / Polska
Chirurgia szczekowo-twarzowa
22.
Portugalija /
Portugal
Cirurgia maxilo-facial
23.
Rumunija /
România
24.
Slovėnija /
Slovenija
Maxilofaciálna kirurgija
25.
Slovakija /
Slovensko
Maxilofaciálna chirurgia
26.
Suomija /
Suomi / Finland
27.
Švedija / Sverige
28.
Jungtinė Karalystė /
United Kingdom
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2007 m. rugsėjo 30 d.
2. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2013 m. vasario 28 d.
3. Nuo 2017–2018 m.
23 lentelė. Biologinės hematologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Biologinė hematologija
(minimali studijų trukmė – 4 metai)
Pavadinimas
1.
Belgija / Belgique / België / Belgien
2.
Bulgarija /
България
Трансфузионна хематология
3.
Čekija /
Česko
4.
Danija / Danmark
5.
Vokietija /
Deutschland
6.
Estija / Eesti
7.
Graikija / Ελλάς
8.
Ispanija / España
9.
Prancūzija / France
Hématologie
10.
Kroatija / Hrvatska
11.
Airija / Ireland
12.
Italija / Italia
13.
Kipras / Κύπρος
14.
Latvija
15.
Lietuva
16.
Liuksemburgas /
Luxembourg
Hématologie biologique
17.
Vengrija /
Magyarország
18.
Malta
19.
Nyderlandai /
Nederland
20.
Austrija /
Österreich
21.
Lenkija / Polska
22.
Portugalija /
Portugal
Hematologia clinica
23.
Rumunija /
România
24.
Slovėnija /
Slovenija
25.
Slovakija /
Slovensko
26.
Suomija /
Suomi / Finland
27.
Švedija / Sverige
28.
Jungtinė Karalystė /
United Kingdom
24 lentelė. Stomatologijos studijų programos ir dermatologijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Stomatologija
(minimali studijų trukmė – 3 metai)
Dermatologija
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /Belgique /
België / Belgien
2.
Bulgarija /
България
3.
Čekija /
Česko
4.
Danija / Danmark
5.
Vokietija /
Deutschland
6.
Estija / Eesti
7.
Graikija / Ελλάς
8.
Ispanija / España
Estomatología (3 pastaba)
9.
Prancūzija / France
Stomatologie
10.
Kroatija / Hrvatska
11.
Airija / Ireland
Dermatology
12.
Italija / Italia
Odontostomatologia (1 pastaba)
13.
Kipras / Κύπρος
14.
Latvija
15.
Lietuva
16.
Liuksemburgas /
Luxembourg
Stomatologie
17.
Vengrija /
Magyarország
18.
Malta
Dermatoloġija
19.
Nyderlandai /
Nederland
20.
Austrija / Österreich
21.
Lenkija / Polska
22.
Portugalija /
Portugal
Estomatologia
23.
Rumunija /
România
24.
Slovėnija /
Slovenija
25.
Slovakija /
Slovensko
26.
Suomija /
Suomi / Finland
27.
Švedija / Sverige
28.
Jungtinė Karalystė /
United Kingdom
Dermatology (2 pastaba)
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1994 m. gruodžio 31 d.
2. Išduoti iki 2021 m. sausio 1 d.
3. Iki 2008 m. vasario 21 d.
25 lentelė. Venerologijos studijų programos ir tropinės medicinos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Venerologija
(minimali studijų trukmė – 4 metai)
Tropinė medicina
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Gynaecologie-verloskunde/ gynécologie-obstétrique / Gynäkologie und Geburtshilfe (4 pastaba)
2.
Bulgarija /
България
3.
Čekija /
Česko
4.
Danija / Danmark
5.
Vokietija /
Deutschland
6.
Estija / Eesti
7.
Graikija / Ελλάς
8.
Ispanija / España
9.
Prancūzija / France
10.
Kroatija / Hrvatska
11.
Airija / Ireland
Genito-urinary medicine
Tropical medicine
12.
Italija / Italia
Medicina tropicale (2 pastaba)
13.
Kipras / Κύπρος
14.
Latvija
15.
Lietuva
16.
Liuksemburgas /
Luxembourg
17.
Vengrija /
Magyarország
Trópusi betegségek
18.
Malta
Mediċina Uro-ġenetali
19.
Nyderlandai /
Nederland
20.
Austrija / Österreich
– Spezifische Prophylaxe und Tropenhygiene
– Klinische Immunologie und
Spezifische Prophylaxe und
Tropenmedizin (1 pastaba)
21.
Lenkija / Polska
Medycyna transportu
22.
Portugalija /
Portugal
Medicina tropical
23.
Rumunija /
România
24.
Slovėnija /
Slovenija
25.
Slovakija /
Slovensko
Tropická medicína
26.
Suomija /
Suomi / Finland
27.
Švedija / Sverige
28.
Jungtinė Karalystė /
United Kingdom
Genito-urinary medicine
(3 pastaba)
Tropical medicine (3 pastaba)
Pastabos:
1. Nuo 2015 m. birželio mėn.
2. Nuo 2020 m. birželio 3 d.
3. Išduoti iki 2021 m. sausio 1 d.
4. Nuo 2024 m.
26 lentelė. Gastroenterologinės chirurgijos studijų programos ir skubiosios medicinos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Gastroenterologinė chirurgija
(minimali studijų trukmė – 5 metai)
Skubioji medicina
(minimali studijų trukmė – 5 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Chirurgie abdominale / Heelkunde op het abdomen (1 pastaba)
2.
Bulgarija /
България
Гастроентерологичнa хирургия (7 pastaba)
Спешна медицина
3.
Čekija /
Česko
– Traumatologie
– Urgentní medicína
4.
Danija / Danmark
Akutmedicin (5 pastaba)
5.
Vokietija /
Deutschland
Visceralchirurgie
6.
Estija / Eesti
Erakorralise meditsiini eriarst
(6 pastaba)
7.
Graikija / Ελλάς
8.
Ispanija / España
9.
Prancūzija / France
Chirurgie viscérale et digestive
10.
Kroatija / Hrvatska
Abdominalna kirurgija
Hitna medicina
11.
Airija / Ireland
Emergency medicine
12.
Italija / Italia
Chirurgia dell'apparato digerente (3 pastaba)
Medicina d’emergenza-urgenza
(2 pastaba)
13.
Kipras / Κύπρος
14.
Latvija
Neatliekamās medicīnas ārsts
(9 pastaba)
15.
Lietuva
Abdominalinė chirurgija
Skubioji medicina (10 pastaba)
16.
Liuksemburgas /
Luxembourg
Chirurgie gastro-entérologique
17.
Vengrija /
Magyarország
Oxyológia és sürgősségi orvostan
18.
Malta
Mediċina tal-Aċċidenti u
l-Emerġenza
Mediċina tal-Emerġenza (4 pastaba)
19.
Nyderlandai /
Nederland
20.
Austrija / Österreich
21.
Lenkija / Polska
Medycyna ratunkowa
22.
Portugalija /
Portugal
23.
Rumunija /
România
Medicină de urgenţă
24.
Slovėnija /
Slovenija
Abdominalna kirurgija
Urgentna medicina
25.
Slovakija /
Slovensko
Gastroenterologická chirurgia
– Úrazová chirurgia
– Urgentná medicína
26.
Suomija /
Suomi /
Finland
Gastroenterologinen kirurgia / Gastroenterologisk kirurgi
Akuuttilääketiede / Akutmedicin
27.
Švedija / Sverige
Akutsjukvård
28.
Jugtinė Karalystė /
United Kingdom
Emergency medicine (8 pastaba)
Pastabos:
1. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 1983 m. sausio 1 d.
2. Nuo 2006 m. vasario 17 d.
3. Panaikinimo data, kaip apibrėžiama šio įstatymo 25 straipsnio 3 dalyje, – 2015 m. birželio 3 d.
4. Nuo 2015 m. rugsėjo 11 d.
5. Nuo 2018 m. vasario mėn.
6. Nuo 2016 m. rugsėjo mėn.
7. Iki 2010 m. rugsėjo 14 d.
8. Išduoti iki 2021 m. sausio 1 d.
9. Nuo 2009–2010 m.
10. Nuo 2013–2014 m.
27 lentelė. Klinikinės neurofiziologijos studijų programos ir dantų, burnos, veido ir žandikaulių chirurgijos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Klinikinė neurofiziologija
(minimali studijų trukmė – 4 metai)
Dantų, burnos, veido ir žandikaulių chirurgija (pagrindinis medicinos gydytojų ir gydytojų odontologų rengimas) (1 pastaba)
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija /
Belgique /
België / Belgien
Stomatologie et chirurgie orale et maxillo-faciale / Stomatologie en mond-, kaak- en aangezichtschirurgie
2.
Bulgarija /
България
Дентална, орална и лицево-челюстна хирургия
3.
Čekija /
Česko
4.
Danija / Danmark
5.
Vokietija /
Deutschland
– Mund-, Kiefer- und Gesichtschirurgie
– Mund-Kiefer-Gesichtschirurgie
(2 pastaba)
6.
Estija / Eesti
7.
Graikija / Ελλάς
Στοματική και Γναθοπροσωπική Χειρουργική (3 pastaba)
8.
Ispanija / España
Neurofisiología clínica
9.
Prancūzija / France
10.
Kroatija / Hrvatska
11.
Airija / Ireland
Clinical neurophysiology
Oral and maxillo-facial surgery
12.
Italija / Italia
13.
Kipras / Κύπρος
Στοµατο-Γναθο-
Προσωποχειρουργική
14.
Latvija
Neirofiziologs (5 pastaba)
Mutes, sejas un žokļu ķirurgs
(7 pastaba)
15.
Lietuva
16.
Liuksemburgas /
Luxembourg
Chirurgie dentaire, orale et
maxillo-faciale
17.
Vengrija /
Magyarország
Arc-állcsont-szájsebészet
18.
Malta
Newrofiżjoloġija Klinika
Kirurġija tal-għadam tal-wiċċ
19.
Nyderlandai /
Nederland
20.
Austrija / Österreich
Mund-, Kiefer- und Gesichtschirurgie
21.
Lenkija / Polska
22.
Portugalija /
Portugal
23.
Rumunija /
România
Chirurgie Orală şi Maxilo-facială
(4 pastaba)
24.
Slovėnija /
Slovenija
25.
Slovakija /
Slovensko
26.
Suomija /
Suomi / Finland
Kliininen neurofysiologia /
Klinisk neurofysiologi
Suu- ja leukakirurgia /
Oral och maxillofacial kirurgi
27.
Švedija / Sverige
Klinisk neurofysiologi
28.
Jungtinė Karalystė /
United Kingdom
Clinical neurophysiology
(6 pastaba)
Oral and maxillo-facial surgery
(6 pastaba)
Pastabos:
1. Rengimas (pagrindinis medicinos gydytojų ir gydytojų odontologų rengimas), kurį baigus gaunamas dantų, burnos, veido ir žandikaulių chirurgo formalios kvalifikacijos į […]
2. Nuo 2006 m.
3. Nuo 2014 m. liepos 10 d.
4. Nuo 2009 m.
5. Nuo 2020–2021 m.
6. Išduoti iki 2021 m. sausio 1 d.
7. Nuo 2016–2017 m.
28 lentelė. Chemoterapinės onkologijos studijų programos ir genetikos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Chemoterapinė onkologija
(minimali studijų trukmė – 5 metai)
Genetika
(minimali studijų trukmė – 4 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
Oncologie médicale / Medische oncologie
Klinische genetica / génétique clinique (1 pastaba)
2.
Bulgarija /
България
Медицинска онкология
Медицинска генетика
3.
Čekija /
Česko
Klinická onkologie
Lékařská genetika
4.
Danija / Danmark
Klinisk genetik
5.
Vokietija /
Deutschland
Humangenetik
6.
Estija / Eesti
Meditsiinigeneetika
7.
Graikija / Ελλάς
Παθολογική Ογκολογία
8.
Ispanija / España
Oncología Médica
9.
Prancūzija / France
– Oncologie
– Oncologie option oncologie medicale (3 pastaba)
Génétique meditavę
10.
Kroatija / Hrvatska
Medicinska genetika (4 pastaba)
11.
Airija / Ireland
Medical oncology
Clinical genetics
12.
Italija / Italia
Oncologia medica
Genetica medica
13.
Kipras / Κύπρος
Ακτινοθεραπευτική Ογκολογία
14.
Latvija
Onkoloģija ķīmijterapija
Medicīnas ģenētika
15.
Lietuva
Chemoterapinė onkologija
Genetika
16.
Liuksemburgas /
Luxembourg
Oncologie médicale
Médecine génétique
17.
Vengrija /
Magyarország
Klinikai onkológia
Klinikai genetika
18.
Malta
Ġenetika Klinika / Medika
19.
Nyderlandai /
Nederland
Klinische genetica
20.
Austrija / Österreich
Medizinische Genetik
21.
Lenkija / Polska
Onkologia kliniczna
Genetyka kliniczna
22.
Portugalija /
Portugal
Oncologia médica
Genética médica
23.
Rumunija /
România
Oncologie medicală
Genetică medicală
24.
Slovėnija /
Slovenija
Internistična onkologija
Klinična genetika
25.
Slovakija /
Slovensko
Klinická onkológia
Lekárska genetica
26.
Suomija /
Suomi /
Finland
Perinnöllisyyslääketiede / Medicinsk genetik
27.
Švedija / Sverige
Onkologi
Klinisk genetik
28.
Jugtinė Karalystė /
United Kingdom
Medical oncology (2 pastaba)
Clinical genetics (2 pastaba)
Pastabos:
1. Nuo 2017 m.
2. Išduoti iki 2021 m. sausio 1 d.
3. Nuo 2017–2018 m.
4. Nuo 2022–2023 m.
29 lentelė. Kardiochirurgijos studijų programos ir sporto medicinos studijų programos pavadinimai
Eil.
Nr.
Valstybė
Kardiochirurgija
(minimali studijų trukmė – 5 metai)
Sporto medicina
(minimali studijų trukmė – 5 metai)
Pavadinimas
Pavadinimas
1.
Belgija / Belgique / België / Belgien
2.
Bulgarija /
България
Лекар – специалист по Кардиохирургия
Лекар – специалист по Спортна медицина
3.
Čekija /
Česko
Kardiochirurg
4.
Danija / Danmark
5.
Vokietija /
Deutschland
Herzchirurgie
6.
Estija / Eesti
Kardiokirurg (1 pastaba)
Spordimeditsiini eriarst (4 pastaba)
7.
Graikija / Ελλάς
Χειρουργική Θώρακος- Καρδιάς/ Κατεύθυνση: Καρδιοχειρουργική (10 pastaba)
8.
Ispanija / España
Cirugía Cardiovascular
9.
Prancūzija / France
10.
Kroatija / Hrvatska
Kardiotorakalne kirurgije
Medicina rada i športa
11.
Airija / Ireland
12.
Italija / Italia
Cardiochirurgia (2 pastaba)
Medicina dello sport e dell’esercizio fisico (5 pastaba)
13.
Kipras / Κύπρος
14.
Latvija
Sirds ķirurgs
Sporta ārsts
15.
Lietuva
Širdies chirurgija
Sporto medicina (6 pastaba)
16.
Liuksemburgas /
Luxembourg
17.
Vengrija /
Magyarország
Szívsebész szakorvos
18.
Malta
Mediċina tal-Isport u l-Eżerċizzju
(7 pastaba)
19.
Nyderlandai /
Nederland
20.
Austrija /
Österreich
Herzchirurgie (3 pastaba)
21.
Lenkija / Polska
Kardiochirurgia
Medycyna sportowa
22.
Portugalija /
Portugal
Cirurgia Cardíaca (9 pastaba)
Especialista em Medicina Desportiva (8 pastaba)
23.
Rumunija /
România
Chirurgie Cardiovasculara
Medicina Sportiva
24.
Slovėnija /
Slovenija
25.
Slovakija /
Slovensko
Kardiochirurgia
26.
Suomija /
Suomi /
Finland
Liikuntalääketiede / idrottsmedicin
27.
Švedija / Sverige
28.
Jugtinė Karalystė /
United Kingdom
Pastabos:
1. Nuo 2014–2015 m.
2. Nuo 2015–2016 m.
3. Nuo 2007–2008 m.
4. Nuo 2016 m. rugsėjo 1 d.
5. Nuo 2017 m. liepos 13 d.
6. Nuo 2023 m. sausio 1 d.
7. Nuo 2011 m. gegužės 31 d.
8. Nuo 2009 m.
9. Nuo 2010 m.
10. Nuo 2024 m.
3.1.4. Šeimos gydytojų formalios kvalifikacijos įrodymai
Lentelė. Šeimos gydytojų formalios kvalifikacijos įrodymų dokumentų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Profesinis vardas
Atskaitos data
1.
Belgija /
Belgique / België / Belgien
Bijzondere beroepstitel van huisarts / Titre professionnel particulier de médecin généraliste
Huisarts / Médecin généraliste
1994 m. gruodžio 31 d.
2.
Bulgarija /
България
Свидетелство за призната специалност по Обща медицина
Лекар-специалист по Обща медицина
2007 m. sausio 1 d.
3.
Čekija /
Česko
Diplom o specializaci všeobecné praktické lékařství
Všeobecný praktický lékař
2004 m. gegužės 1 d.
4.
Danija / Danmark
Bevis for tilladelse til at betegne sig som speciallæge i almen medicin
Almen praktiserende læge / Speciallæge i almen medicin
1994 m. gruodžio 31 d.
5.
Vokietija /
Deutschland
Zeugnis über die spezifische Ausbildung in der Allgemeinmedizin
Facharzt / Fachärztin für Allgemeinmedizin
1994 m. gruodžio 31 d.
6.
Estija / Eesti
Residentuuri lõpetamist tõendav tunnistus
Diplom peremeditsiini erialal
Perearst
2004 m. gegužės 1 d.
7.
Graikija / Ελλάς
Tίτλος ιατρικής ειδικότητας γενικής ιατρικής
Iατρός µε ειδικότητα γενικής ιατρικής
1994 m. gruodžio 31 d.
8.
Ispanija / España
Título de especialista en medicina familiar y
comunitaria
Especialista en medicina familiar y comunitaria
1994 m. gruodžio 31 d.
9.
Prancūzija / France
Diplômes d’études spécialisées de médecine générale accompagnés du diplôme d’Etat de docteur en médecine
Médecin qualifié en médecine générale
1994 m. gruodžio 31 d.
10.
Kroatija / Hrvatska
Diploma o specijalističkom usavršavanju
Specijalist obiteljske medicine
2013 m. liepos 1 d.
11.
Airija / Ireland
Certificate of specific qualifications in general medical practice
Certificate of specific qualifications in general practice (3pastaba)
General medical practitioner
General practitioner (3 pastaba)
1994 m. gruodžio 31 d.
12.
Italija / Italia
– Attestato di formazione specifica in medicina generale
– Diploma di formazione specifica in medicina generale
Medico di medicina generale
1994 m. gruodžio 31 d.
13.
Kipras / Κύπρος
Τίτλος Ειδικότητας Γενικής Ιατρικής
Ιατρός Γενικής Ιατρικής
2004 m. gegužės 1 d.
14.
Latvija
1. Ģimenes ārsta sertifikāts (2 pastaba)
2. Ārstniecības personas sertifikāts ģimenes (vispārējās prakses) ārsta specialitātē
Ģimenes (vispārējās prakses) ārsts
2004 m. gegužės 1 d.
15.
Lietuva
1. Šeimos gydytojo rezidentūros pažymėjimas
2. Rezidentūros pažymėjimas (šeimos gydytojo profesinė kvalifikacija)
Šeimos medicinos gydytojas
Šeimos gydytojas
2004 m. gegužės 1 d.
16.
Liuksemburgas /
Luxembourg
1. Diplôme de formation spécifique en medicine générale
2. Diplôme d’études spécialisées en médecine - médecine génerale
Médecin généraliste
Docteur en médecine, médecin- généraliste
1994 m. gruodžio 31 d.
2021 m. rugsėjo 15 d.
17.
Vengrija /
Magyarország
Háziorvostan szakorvosa bizonyítvány
Háziorvostan szakorvosa
2004 m. gegužės 1 d.
18.
Malta
Ċertifikat ta’ Speċjalista Mediku fil-Mediċina tal-Familja
Tabib Speċjalista fil-Mediċina tal-Familja
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Certificaat van inschrijving in een specialistenregister van huisartsen Diploma geneeskundig specialist
Huisarts
1994 m. gruodžio 31 d.
20.
Austrija / Österreich
Diplom über die besondere Ausbil dung in der Allgemeinmedizin
Arzt für Allgemeinmedizin
1994 m. gruodžio 31 d.
21.
Lenkija / Polska
Dyplom uzyskania tytułu specjalisty w dziedzinie medycyny rodzinnej
Specjalista w dziedzinie medycyny rodzinnej
2004 m. gegužės 1 d.
22.
Portugalija / Portugal
Título de especialista em medicina geral e familiar
Especialista em medicina geral e familiar
1994 m. gruodžio 31 d.
23.
Rumunija / România
Certificat de medic specialist medicină de familie
Medic specialist medicină de familie
2007 m. sausio 1 d.
24.
Slovėnija / Slovenija
Potrdilo o opravljenem specialističnem izpitu iz družinske medicine
Specialist družinske medicine /
Specialistka družinske medicine
2004 m. gegužės 1 d.
25.
Slovakija / Slovensko
Diplom o špecializácii v odbore „všeobecné lekárstvo“
Všeobecný lekár
2004 m. gegužės 1 d.
26.
Suomija /
Suomi / Finland
Todistus yleislääketieteen erityiskoulu tuksesta / Bevis om särskild allmänläkarutbildning
Yleislääketieteen erityiskoulutuksen suorittanut laillistettu lääkäri / Legiti merad läkare som har fullgjort särskild allmänläkarutbildning
1994 m. sausio 1 d.
27.
Švedija / Sverige
Bevis om specialistkompetens i allmänmedicin
Specialist i allmänmedicin
1994 m. gruodžio 31 d.
28.
Jungtinė Karalystė /
United Kingdom
Certificate of completion of training (1 pastaba)
General practitioner
1994 m. gruodžio 31 d.
Pastabos:
1. Išduoti iki 2021 m. sausio 1 d.
2. Iki 2012 m. gruodžio 31 d.
3. Nuo 2020–2021 m.
3.2. BENDROSIOS PRAKTIKOS SLAUGYTOJAS
3.2.1. Bendrosios praktikos slaugytojų studijų ir mokymo programa
Bendrosios praktikos slaugytojų rengimą, kurį baigus įteikiamas formalios kvalifikacijos įrodymas, sudaro dvi dalys:
A. Teorinis rengimas
a. Slauga:
– Sveikatos ir slaugos pobūdis, etika ir bendrieji principai, įskaitant į asmenį orientuotos priežiūros teorijas
– Slaugos principai, susiję su:
– bendrąja ir specialiąja medicina
– bendrąja ir specialiąja chirurgija
– vaiko priežiūra ir pediatrija
– nėščiųjų ir pagimdžiusių moterų priežiūra
– psichikos sveikata ir psichiatrija
– senyvo amžiaus žmonių priežiūra ir geriatrija
– Įrodymais grindžiama slaugos praktika ir moksliniai tyrimai
b. Bendrieji sveikatos mokslai:
– Anatomija ir fiziologija
– Patologija
– Bakteriologija, virusologija ir parazitologija
– Biofizika, biochemija ir radiologija
– Dietologija
– Higiena:
– profilaktika
– sveikatos mokymas
– Farmakologija
c. Socialiniai mokslai:
– Sociologija
– Psichologija
– Administravimo ir vadybos principai
– Mokymo principai
– Socialinės ir sveikatos sričių teisės aktai
– Slaugos teisiniai aspektai
d. Mokslas ir technologijos:
– E. sveikata
B. Klinikinis rengimas
– Slauga, susijusi su:
– bendrąja ir specialiąja medicina
– bendrąja ir specialiąja chirurgija
– vaiko priežiūra ir pediatrija
– nėščiųjų priežiūra
– psichikos sveikata ir psichiatrija
– senyvo amžiaus žmonių priežiūra ir geriatrija
– slauga bendruomenėse
– į asmenį orientuotu požiūriu
– Mokslas ir technologijos:
– E. sveikata
Vienas ar daugiau šių dalykų gali būti įtraukta į kitus dėstomuosius dalykus arba mokoma kartu su jais.
Teorinis rengimas turi būti pagrindinis ir derinamas su klinikiniu rengimu taip, kad būtų įgyjamos reikiamos šiame priede nurodytos žinios ir įgūdžiai.
3.2.2. Bendrosios praktikos slaugytojų formalios kvalifikacijos įrodymai
Lentelė. Bendrosios praktikos slaugytojų formalios kvalifikacijos įrodymų pavadinimai
Eil.Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Profesinis vardas
Atskaitos data
1.
Belgija /
Belgique /
België /
Belgien
– Diploma gegradueerde verpleger / verpleegster/ Diplôme d'infirmier(ère) gradué(e) / Diplom eines (einer) graduierten Krankenpflegers (-pflegerin)
– Diploma in de ziekenhuisver- pleegkunde / Brevet d'infirmier(ère) hospitalier(ère) / Brevet eines (einer) Krankenpflegers
(-pflegerin)
– Brevet van verpleegassistent(e) / Brevet
d'hospitalier(ère) / Brevet einer Pflegeassistentin
– De erkende opleidingsinstituten / Les établissements d'enseignement reconnus / Die anerkannten Ausbildungsanstalten
– De bevoegde Examencommissie van de Vlaamse Gemeenschap / Le Jury compétent d'enseignement de la Communauté française / Der zuständige Prüfungsausschüß der Deutschsprach […]
– Hospitalier(ère) / Verpleegassis-tent(e)
– Infirmier(ère) hospitalier(ère) / Ziekenhuisver-pleger
(-verpleegster)
1979 m. birželio 29 d.
2.
Bulgarija /
България
Диплома за висше образование на образователно-квалификационна степен „Бакалавър“ с професионална квалификация „Медицинска сестра“
Университет
Медицинска сестра
2007 m. sausio 1 d.
3.
Čekija / Česko
Diplom o ukončení studia ve studijním programu ošetřovatelství ve studijním oboru všeobecná sestra (bakalář, Bc.) (9 pastaba)
Diplom o ukončení studia ve studijním programu Všeobecné ošetřovatelství (6 pastaba)
Diplom o ukončení studia ve studijním `oboru diplomovaná všeobecná sestra (diplomovaný specialista, DiS.), prie jo pridedamas šis sertifikatas: Vysvědčení o absolutoriu
Vysoká škola zřízená nebo uznaná státem
Vyšší odborná škola zřízená nebo uznaná státem
– Všeobecná sestra
2004 m. gegužės 1 d.
4.
Danija /
Danmark
Bevis for uddannelsen til professionsbachelor i sygepleje
Professionshøjskole
Sygeplejerske
1979 m. birželio 29 d.
5.
Vokietija /
Deutsch-land
1. Zeugnis über die staatliche Prüfung in der Krankenpflege
2. Zeugnis über die staatliche Prüfung der beruflichen Pflegeausbildung (11 pastaba)
3. Zeugnis über die Prüfung der hochschulischen Pflegeausbildung (11 pastaba)
1. Staatlicher Prüfungsausschuss
2. Hochschule (11 pastaba)
1. Gesundheits- und Kranken-pflegerin / Gesundheits- und Krankenpfleger
2. Pflege
fachfrau / Pflegefachmann (11 pastaba)
3. Gesundheits- und Kinderkranken-
pflegerin / Gesundheits- und Kinderkranken-pfleger /
Gesundheits- und Kinderkrankenpflegefachperson (11 pastaba)
4. Altenpflegerin / Altenpfleger / Altenpflege-fachperson (11 pastaba)
1979 m. birželio 29 d.
6.
Estija / Eesti
1. Diplom õe erialal
2. Õe põhikoolituse diplom
3. Õe põhiõpe diplom
1. Tallinna Meditsiinikool
Tartu Meditsiinikool
Kohtla-Järve Meditsiinikool
2. Tallinna Tervishoiu Kõrgkool
3. Tartu Tervishoiu Kõrgkool
õde
2004 m. gegužės 1 d.
7.
Graikija /
Ελλάς
1. Πτυχίο Νοσηλευτικής Παν/µίου
Αθηνών
2. Πτυχίο Νοσηλευτικής Τεχνολογικών Εκπαιδευτικών Ιδρυµάτων (Τ.Ε.Ι.)
3. Πτυχίο Αξιωµατικών Νοσηλευτικής
4. Πτυχίο Αδελφών Νοσοκόµων πρώην Ανωτέρων Σχολών Υπουργείου Υγείας και Πρόνοιας
5. Πτυχίο Αδελφών Νοσοκόµων και Επισκεπτριών πρώην Ανωτέρων Σχολών Υπουργείου Υγείας και Πρόνοιας
6. Πτυχίο Τµήµατος Νοσηλευτικής
7. Πτυχίο Τμήματος Νοσηλευτικής Πανεπιστήμιου Πελοποννήσου
1. Πανεπιστήµιο Αθηνών
2. Τεχνολογικά Εκπαιδευτικά Ιδρύµατα Υπουργείο Εθνικής Παιδείας και Θρησκευµάτων
3. Υπουργείο Εθνικής 'Αµυνας
4. Υπουργείο Υγείας και Πρόνοιας
5. Υπουργείο Υγείας και Πρόνοιας
6. ΚΑΤΕΕ Υπουργείου Εθνικής Παιδείας και Θρησκευµάτων
7. Πανεπιστήμιο Πελοποννήσου
∆ιπλωµατούχος ή πτυχιούχος νοσο- κόµος, νοσηλευτής ή νοσηλεύτρια
1981 m. sausio 1 d.
8.
Ispanija /
España
Título de Diplomado universitario en Enfermería
Titulo de Graduado/a en Enfermería
– Ministerio de Educación y Cultura
– El rector de una universidad
– El rector de una Universidad
Enfermero/a diplomado/a
Graduado/a en Enfermería
1986 m. sausio 1 d.
1986 m. sausio 1 d.
9.
Prancūzija /
France
– Diplôme d'État d'infirmier(ère)
– Diplôme d'État d'infirmier(ère) délivré en vertu du décret no 99-1147 du 29 décembre 1999
Le ministère de la santé
Infirmer(ère)
1979 m. birželio 29 d.
10.
Kroatija /
Hrvatska
1. Svjedodžba „medicinska sestra opće njege / medicinski tehničar opće njege“
2. Svjedodžba „prvostupnik (baccalaureus) sestrinstva / prvostupnica (baccalaurea) sestrinstva“
1. Srednje strukovne škole koje izvode program za stjecanje kvalifikacije „medicinska sestra opće njege / medicinski tehničar opće njege“
2. Medicinski fakulteti sveučilišta u Republici Hrvatskoj
Sveučilišta u Republici Hrvatskoj
Veleučilišta u Republici Hrvatskoj
1. Medicinska sestra opće njege / medicinski tehničar opće njege
2. Prvostupnik (baccalaureus) sestrinstva /
prvostupnica (baccalaurea) sestrinstva
2013 m. liepos 1 d.
11.
Airija /
Ireland
1. Certificate of Registered General Nurse (1 pastaba)
2. B.Sc. in Nursing Studies (General) approved by the NMBI (2 pastaba)
3. B.Sc. in Children’s and General (Integrated) Nursing approved by the NMBI (2 pastaba)
1. An Bord Altranais (The Nursing Board) [up to 1.10.2012];
Bórd Altranais agus Cnáimhseachais na hEireann (The Nursing and Midwifery Board of Ireland) [from 2.10.2012]
2. Third-level Institution delivering the B.Sc. in Nursing Studies approved by the NMBI [as of September 2002]
3. Third-level Institution delivering the B.Sc. in Children’s and General (Integrated) Nursing approved by the NMBI [as of September 2006]
Registered General Nurse (RGN)
1979 m.
birželio 29 d.
12.
Italija /
Italia
1. Diploma di infermiere professionale (4 pastaba)
2. Diploma di laurea in infermieristica (5 pastaba)
1. Scuole riconosciute dallo Stato (4 pastaba)
2. Università (5 pastaba)
1. Infermiere professionale
(4 pastaba)
2. Infermiere
(5 pastaba)
1979 m. birželio 29 d.
13.
Kipras / Κύπρος
∆ίπλωµα Γενικής Νοσηλευτικής
Πτυχίο Νοσηλευτικής Τεχνολογικού Πανεπιστημίου Κύπρου
Πτυχίο Νοσηλευτικής Ευρωπαϊκού Πανεπιστημίου Κύπρου
Πτυχίο Νοσηλευτικής Πανεπιστημίου Λευκωσίας - BSc in Nursing
Πτυχίο Γενικής Νοσηλευτικής
Νοσηλευτική Σχολή
Τεχνολογικό Πανεπιστήμιο Κύπρου
Ευρωπαϊκό Πανεπιστήμιο Κύπρου
Πανεπιστήμιο Λευκωσίας University of Nicosia
Σχολή Επιστημών Υγείας, Πανεπιστήμιο Frederick
Εγγεγραµµένος Νοσηλευτής
Νοσηλευτής(τρια) Γενικής Νοσηλευτικής
2004 m. gegužės 1 d.
14.
Latvija
1. Diploms par māsas kvalifikācijas iegūšanu
2. Māsas diploms
1. Māsu skolas
2. Universitātes tipa augstskola pamatojoties uz Valsts eksāmenu komisijas lēmumu
Māsa
2004 m. gegužės 1 d.
15.
Lietuva
1. Aukštojo mokslo diplomas, nurodantis suteiktą bendrosios praktikos slaugytojo profesinę kvalifikaciją
2. Aukštojo mokslo diplomas (neuniversitetinės studijos), nurodantis suteiktą bendrosios praktikos slaugytojo profesinę kvalifikaciją
3. Bakalauro diplomas (slaugos bakalauro kvalifikacinis laipsnis ir bendrosios praktikos slaugytojo profesinė kvalifikacija)
4. Profesinio bakalauro diplomas (slaugos profesinio bakalauro kvalifikacinis laipsnis ir bendrosios praktikos slaugytojo profesinė kvalifikacija)
1. Universitetas
2. Kolegija
3. Universitetas
4. Kolegija
Bendrosios praktikos slaugytojas
2004 m. gegužės 1 d.
16.
Liuksembur-gas /
Luxembourg
– Diplôme d'État d'infirmier
– Diplôme d'État d'infirmier hospitalier gradué (7 pastaba)
– Brevet de Technicien Supérieur - Spécialité: Infirmier responsable en soins généraux (8 pastaba)
Ministère de l'éducation nationale, de la formation professionnelle et des sports
Lycée Technique pour Professions de Santé
Infirmier
1979 m. birželio 29 d.
17.
Vengrija /
Magyaror-szág
1. Ápoló bizonyítvány
2. Ápoló oklevél
3. Okleveles ápoló oklevél
1. Szakképző iskola
2. Felsőoktatási intézmény
3. Felsőoktatási intézmény
Ápoló
2004 m. gegužės 1 d.
18.
Malta
Lawrja jew diploma fl-istudji tal-infermerija
Università ta' Malta
Infermier Registrat tal-Ewwel Livell
2004 m. gegužės 1 d.
19.
Nyderlandai / Nederland
1. Diploma's verpleger A, verpleegster A,
verpleegkundige A
2. Diploma verpleegkundige MBOV (Middelbare Beroepsopleiding Verpleegkundige)
3. Diploma verpleegkundige HBOV (Hogere Beroepsopleiding Verpleegkundige)
4. Diploma Beroepsonderwijs verpleegkundige – Kwalificatieniveau 4
5. Diploma hogere beroepsopleiding verpleegkundige – Kwalificatieniveau 5
1. Door een van overheidswege benoemde examencommissie
2. Door een van overheidswege benoemde examencommissie
3. Door een van overheidswege benoemde examencommissie
4. Door een van overheidswege aangewezen opleidingsinstelling
5. Door een van overheidswege aangewezen opleidingsinstelling
Verpleegkundige
1979 m. birželio 29 d.
20.
Austrija /
Österreich
1. Diplom über die Ausbildung in der all-gemeinen Gesundheits- und Krankenpflege
2. Diplom als „Diplomierte Krankenschwester, Diplomierter Krankenpfleger“
3. Diplom über den Abschluss des Fachhochschul- Bachelorstudiengangs „Gesundheits- und Krankenpflege“
1. Schule für allgemeine Gesundheits- und Krankenpflege
2. Allgemeine Krankenpflegeschule
3. Fachhochschulrat / Fachhochschule
– Diplomierte Gesundheits- und Krankenschweste
– Diplomierter Gesundheits- und Krankenpfleger
1994 m. sausio 1 d.
21.
Lenkija /
Polska
– Dyplom ukończenia studiów wyższych na kierunku pielęgniarstwo z tytułem „magister pielęgniarstwa“
– Dyplom ukończenia studiów wyższych zawodowych na kierunku / specjalności pielęgniarstwo z tytułem „licencjat pielęgniarstwa“
Instytucja prowadząca kształcenie na poziomie wyższym uznana przez właściwe władze
Pielegniarka
2004 m. gegužės 1 d.
22.
Portuga-lija / Portugal
1. Diploma do curso de enfermagem geral (12 pastaba)
2. Diploma / carta de curso de bacharelato em enfermagem
3. Diploma / Carta de curso de licenciatura em enfermagem
1. Escolas de Enfermagem (12 pastaba)
2. Escolas Superiores de
Enfermagem
3. Escolas Superiores de Enfermagem; Escolas Superiores de Saúde
Enfermeiro
1986 m. sausio 1 d.
23.
Rumunija /
România
1. Diplomă de absolvire de asistent medical generalist cu studii superioare de scurtă durată
1. Universităţi
Asistent medical generalist
2007 m. sausio 1 d.
2. Diplomă de licenţă de asistent medical generalist cu studii superioare de lungă durată
3. Certificat de competenţe profesionale (de asistent medical generalist)
4. Certificat de calificare nivel 5
5. Certificat de calificare profesională nivel 5
2. Universităţi
3. Ministerul Educaţiei Naţionale
24.
Slovėnija /
Slovenija
Diploma, s katero se podeljuje strokovni naslov „diplomirana medicinska sestra / diplomirani zdravstvenik“
1. Univerza
2.Visoka strokovna šola
Diplomirana
medicinska sestra / Diplomirani zdravstvenik
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
1. DIPLOM ošetrovateľstvo „magister“ („Mgr.“
2. DIPLOM ošetrovateľstvo „bakalár“ („Bc.“)
3. DIPLOM diplomovaná všeobecná sestra
1. Vysoká škola / Univerzita
2. Vysoká škola / Univerzita
3. Stredná zdravotnícka škola
Sestra
2004 m. gegužės 1 d.
26.
Suomija /
Suomi / Finland
1. Sairaanhoitajan tutkinto / Sjukskötarexamen
2. Sosiaali- ja terveysalan ammattikorkeakou-lututkinto, sairaanhoitaja (AMK) / Yrkeshögskoleexamen inom hälsovård och det sociala området, sjukskötare (YH)
1. Terveydenhuolto-oppilaitokset /
Hälsovårdsläroans-talter
2. Ammattikorkeakoulut /
Yrkeshögskolor
Sairaanhoitaja / Sjukskötare
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Sjuksköterskeexamen
Universitet eller högskola
Sjuksköterska
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United
Kingdom
A qualification approved by the Nursing and Midwifery Council or one of its predecessor bodies as attesting to the completion of training required for general nurses by A […]
(10 pastaba)
Education institutions approved by the Nursing and Midwifery Council or one of its predecessor bodies
Registered Nurse – Adult
1979 m. birželio 29 d.
Pastabos:
1. Šį formalios kvalifikacijos įrodymą įgijusio asmens kvalifikacija pripažįstama vadovaujantis automatinio profesinės kvalifikacijos pripažinimo principu, jei jis išduot […]
2. Ši informacija apie kvalifikacijos įrodymą buvo įtraukta siekiant užtikrinti, kad Airijoje studijas baigusių asmenų kvalifikacija būtų pripažįstama vadovaujantis autom […]
3. Šia informacija apie kvalifikacijos įrodymą pakeičiami ankstesni Jungtinės Karalystės įrašai siekiant užtikrinti, kad Jungtinėje Karalystėje studijas baigusių asmenų k […]
4. Galioja iki 2001 m.
5. Nuo 2001–2002 m.
6. Nuo 2018–2019 m.
7. Iki 2012 m. rugsėjo 14 d.
8. Nuo 2012 m. rugsėjo 15 d.
9. Iki 2018 m. gruodžio 31 d.
10. Išduoti iki 2021 m. sausio 1 d.
11. Nuo 2020 m. sausio 1 d.
12. Iki 2024 m. balandžio 1 d.
3.3. GYDYTOJAS ODONTOLOGAS
3.3.1. Gydytojų odontologų studijų programa
Į gydytojų odontologų studijų, kurias baigus įteikiamas formalios kvalifikacijos įrodymas, programą įtraukiami bent jau toliau išvardyti dalykai.
Vienas ar daugiau šių dalykų gali būti įtraukta į kitus dėstomuosius dalykus arba mokoma kartu su jais.
A. Pagrindiniai dalykai:
– Chemija
– Fizika
– Biologija, genetika ir regeneracinė medicina
B. Medicinos ir biologijos bei bendrosios medicinos dalykai:
– Anatomija
– Embriologija
– Histologija, įskaitant citologiją
– Fiziologija
– Biochemija (arba fiziologinė chemija)
– Patologinė anatomija
– Bendroji patologija
– Farmakologija
– Mikrobiologija
– Higiena
– Prevencinė medicina ir odontologinė visuomenės sveikata
– Radiologija
– Fizinė medicina ir reabilitacija
– Bendroji chirurgija
– Vidaus ligos, įskaitant vaikų ligas
– Otorinolaringologija
– Dermatovenerologija
– Bendroji psichologija, psichopatologija, neurologija
– Anesteziologija
– Imunologija
C. Tiesiogiai su odontologija susiję dalykai:
– Dantų protezavimas
– Odontologinės medžiagos ir įranga
– Konservatyvioji odontologija
– Prevencinė odontologija
– Skausmo malšinimo ir raminamosios priemonės odontologijoje
– Specialioji chirurgija
– Specialioji patologija
– Klinikinė praktika
– Vaikų odontologija
– Ortodontija
– Periodontologija
– Odontologinė radiologija
– Dantų sąkandis ir žandikaulio funkcija
– Veiklos vadyba, profesionalumas, etika ir teisės aktai
– Gydytojo odontologo veiklos socialiniai aspektai
– Geriatrinė odontologija
– Burnos implantologija
– Tarpšakiniu bendradarbiavimu grindžiama priežiūra
– Odontologijoje naudojamos skaitmeninės technologijos
3.3.2. Gydytojų odontologų formalios kvalifikacijos įrodymai
Lentelė. Gydytojų odontologų formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos
įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Pažymėjimas, išduotas kartu su kvalifikacijos įrodymu
Profesinis vardas
Atskaitos data
1.
Belgija / Belgique /
België /
Belgien
Diploma van tandarts / Diplôme licencié en science dentaire
– De universiteiten /
Les universités
– De bevoegde
Examencommissie
van de Vlaamse Gemeenschap / Le Jury
compétent
d'enseignement de la Communauté française
Licentiaat in
de tandheel- kunde /
Licencié en science
dentaire
1980 m. sausio 28 d.
2.
Bulgarija /
България
Диплома за висше образование на образователно-квалификационна степен „Магистър“ по „Дентална медицина“ с професионална квалификация „Магистър-лекар по дентална медицина“
Университет
Лекар по дентална медицина
2007 m. sausio 1 d.
3.
Čekija /
Česko
Diplom o ukončení studia ve studijním programu zubní lékařství (doktor zubního lékařství, MDDr)
Lékařská fakulta univerzity v České republice
Zubní lékař
2004 m. gegužės 1 d.
4.
Danija /
Danmark
Bevis for kandida tuddannelsen i odontologi (cand.odont.)
Universitet
1. Autorisation som tandlæge
2. Tilladelse til selvstændigt virke som tandlæge
Tandlæge
1980 m. sausio 28 d.
5.
Vokietija /
Deutschland
Zeugnis über die
Zahnärztliche Prüfung
Zuständige Behörden
Zahnarzt
1980 m. sausio 28 d.
6.
Estija / Eesti
Hambaarstikraad Degree in Dentistry (DD)
Diplom hambaarstiteaduse õppekava
läbimise kohta
Tartu Ülikool
Hambaarst
2004 m. gegužės 1 d.
7.
Graikija /
Ελλάς
Πτυχίo Οδovτιατρικής
Παvεπιστήµιo
Οδοντίατρος ή χειρούργος οδοντίατρος
1981 m. sausio 1 d.
8.
Ispanija /
España
Título de Licenciado en
Odontología
Título de Graduado/a en Odontología
El rector de una
universidad
El rector de una Universidad
Licenciado en Odontología
Graduado/a en Odontología
1986 m. sausio 1 d.
1986 m. sausio 1 d.
9.
Prancūzija /
France
Diplôme d'État de docteur en chirurgie dentaire
Universités
Chirurgien-dentiste
1980 m. sausio 28 d.
10.
Kroatija /
Hrvatska
Diploma „doktor dentalne medicine / doktorica dentalne medicine“
Fakulteti sveučilišta u
Republici Hrvatskoj
Doktor dentalne medicine /
doktorica dentalne medicine
2013 m. liepos 1 d.
11.
Airija /
Ireland
– Bachelor in Dental Science
(B.Dent.Sc.)
– Bachelor of Dental Surgery (BDS)
– Licentiate in Dental Surgery (LDS)
– Universities
– Royal College of Surgeons in Ireland
– Dentist
– Dental
Practitioner
– Dental surgeon
1980 m. sausio 28 d.
12.
Italija / Italia
Diploma di laurea in Odontoiatria e Protesi Dentaria
Università
Diploma di abilitazione
all'esercizio della
professione di odontoiatra
Odontoiatra
1980 m. sausio 28 d.
13.
Kipras /
Κύπρος
1.Πιστοποιητικό Εγγραφής Οδοντιάτρου
2. Πτυχίο Οδοντιατρικής
1. Οδοντιατρικό Συµβούλιο
2. Ευρωπαϊκο Πανεπιστημιο Κυπρου
Οδοντίατρος
2004 m. gegužės 1 d.
2017 m. rugsėjo 1 d.
14.
Latvija
Zobārsta diploms
– Universitātes tipa augstskola
– Universitāte
– Sertifikāts kompetentas iestādes izsniegts
dokuments, kas apliecina, ka persona ir nokārtojusi sertifikācijas eksāmenu zobārstniecībā
(8 pastaba)
– Ārstniecības personas sertifikāts zobārsta pamat specialitātē
(9 pastaba)
Zobārsts
2004 m. gegužės 1 d.
15.
Lietuva
1. Aukštojo mokslo diplomas, nurodantis suteiktą gydytojo odontologo kvalifikaciją
2. Magistro diplomas (odontologijos magistro kvalifikacinis laipsnis ir gydytojo odontologo kvalifikacija)
Universitetas
1. Internatūros pažymėjimas, nurodantis suteiktą gydytojo odontologo profesinę kvalifikaciją
2. Internatūros pažymėjimas (gydytojo odontologo profesinė kvalifikacija)
Gydytojas odontologas
2004 m. gegužės 1 d.
16.
Liuksembur-gas /
Luxembourg
Diplôme d'État de docteur en médecine dentaire
Jury d'examen d'État
Médecin-dentiste
1980 m. sausio 28 d.
17.
Vengrija /
Magyarország
Okleveles fogorvos doktor oklevél (doctor medicinae dentariae, dr. med. dent)
Egyetem
Fogorvos
2004 m. gegužės 1 d.
18.
Malta
Lawrja fil- Kirurġija
Dentali
Universita´ ta Malta
Kirurgu Dentali
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
1. Universitair getuigschrift van een met goed gevolg afgelegd tandartsexamen
2. Master of Science in de Tand heelkunde (6 pastaba)
Faculteit Tandheelkunde
Tandarts
1980 m. sausio 28 d.
20.
Austrija / Österreich
Bescheid über die Verleihung des akademischen Grades „Doktor der Zahnheilkunde“
– Medizinische Universität
– Medizinische Fakultät der Universität
Zahnarzt
1994 m. sausio 1 d.
21.
Lenkija /
Polska
Dyplom ukończenia studiów wyższych na kierunku lekarsko- dentystycznym z tytułem „lekarz dentysta“
Szkoły wyższe
Świadectwo złożenia Lekarsko – Dentystycznego Egzaminu Państwowego (1 pastaba)/
Świadectwo złożenia Lekarsko-Dentystycznego Egzaminu Końcowego (2 pastaba)
Zaświadczenie o ukończeniu stażu podyplomowego
(3 pastaba)
Lekarz dentysta
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
– Carta de curso de licenciatura em medicina dentária
– Mestrado integrado em medicina dentária
– Faculdades
– Institutos Superiores
Médico dentista
1986 m. sausio 1 d.
2006 m. kovo 24 d.
23.
Rumunija /
România
Diplomă de licenţă de medic dentist
Diploma de licenţă și master
(4 pastaba)
– Universităţi
– Ministerul Educaţiei Naţionale (4 pastaba)
Medic dentist
Doctor-medic stomatolog (5 pastaba)
2003 m. spalio 1 d.
24.
Slovėnija /
Slovenija
Diploma, s katero se podeljuje strokovni naslov „doktor dentalne medicine / doktorica dentalne medicine“
– Univerza
Potrdilo o opravljenem strokovnem izpitu za poklic
doktor dentalne medicine / doktorica dentalne medicine
Doktor dentalne medicine / Doktorica dentalne medicine
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
DIPLOM zubné lekárstvo doktor zubného lekárstva („MDDr.“)
Univerzita
Zubný lekár
2004 m. gegužės 1 d.
26.
Suomija /
Suomi /
Finland
Hammaslääketieteen lisensiaatin tutkinto / Odontologie licentiatexamen
– Helsingin yliopisto / Helsingfors universitet
– Oulun yliopisto
– Itä-Suomen yliopisto
– Turun yliopisto
Sosiaali- ja tervey salan lupa- ja valvontaviraston päätös käytännön palvelun hyväksy misestä / Beslut av Tillstånds- och till synsverket för social- och hälso vården om  […]
Hammaslää-
käri/
Tandläkare
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Tandläkarexamen
Universitetet
ellerhögskola
Bevis om legitimation som tandläkare, utfärdat av Socialstyrelsen
Tandläkare
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United
Kingdom
– Bachelor of Dental Surgery (BDS or B.Ch.D.) (7 pastaba)
– Licentiate in Dental Surgery
(7 pastaba)
– Universities
– Royal Colleges
– Dentist
– Dental practitioner
– Dental surgeon
1980 m. sausio 28 d.
Pastabos:
1. Iki 2012 m.
2. Nuo 2013 m.
3. Kartu su formalios kvalifikacijos įrodymu turėtų būti išduodamas pažymėjimas, patvirtinantis, kad po studijų buvo atlikta internatūra (lenk. staż podyplomowy). Tai net […]
4. Nuo 2011 m. spalio 1 d.
5. Nuo 2017 m. rugsėjo 1 d.
6. Nuo 2002–2003 m.
7. Išduoti iki 2021 m. sausio 1 d.
8. Iki 2012 m. gruodžio 31 d.
9. Nuo 2013 m. sausio 1 d.
10. Kartu su formalios kvalifikacijos įrodymu reikalaujama išduoto pažymėjimo dėl rengimo, kuris prasidėjo iki 2011 m. rugpjūčio 1 d. ir buvo baigtas iki tos dienos pagal […]
3.3.3. Gydytojų odontologų specialistų formalios kvalifikacijos įrodymai
1 lentelė. Gydytojų odontologų ortodontijos specializacijos specialistų formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Atskaitos data
1.
Belgija / Belgique / België / Belgien
Titre professionnel particulier de dentiste spécialiste en orthodontie / Bijzondere beroepstitel van tandarts specialist in de orthodontie
Ministre de la Santé publique / Minister bevoegd voor Volksgezondheid
2005 m. sausio 27 d.
2.
Bulgarija /
България
Свидетелство за призната специалност по „Ортодонтия“
Факултет по дентална медицина към Медицински университет
2007 m. sausio 1 d.
3.
Čekija /
Česko
Diplom o specializaci (v oboru ortodoncie)
1. Institut postgraduálního vzdělávání ve zdravotnictví
2. Ministerstvo zdravotnictví
2007 m. liepos 19 d.
4.
Danija / Danmark
Bevis for tilladelse til at betegne sig som special- tandlæge i ortodonti
Sundhedsstyrelsen
Styrelsen for Patientsikkerhed
1980 m. sausio 28 d.
5.
Vokietija /
Deutschland
Fachzahnärztliche Anerkennung für Kieferortho- pädie
Landeszahnärztekammer
1980 m. sausio 28 d.
6.
Estija / Eesti
Residentuuri lõputunnistus ortodontia erialal
Ortodontia residentuuri lõpetamist tõendav tunnistus
Tartu Ülikool
2004 m. gegužės 1 d.
7.
Graikija / Ελλάς
Τίτλoς Οδovτιατρικής ειδικότητας της Ορθoδov-τικής
– Περιφέρεια
– Νoµαρχιακή Αυτoδιoίκηση
– Νoµαρχία
1981 m. sausio 1 d.
8.
Ispanija / España
9.
Prancūzija / France
Titre de spécialiste en orthodontie
Conseil National de l'Ordre des chirurgiens dentistes
1980 m. sausio 28 d.
10.
Kroatija / Hrvatska
11.
Airija / Ireland
Certificate of specialist dentist in orthodontics
Competent authority recognised for this purpose by the competent minister
1980 m. sausio 28 d.
12.
Italija / Italia
Diploma di specialista in Ortognatodonzia
Università
2005 m. gegužės 21 d.
13.
Kipras / Κύπρος
Πιστοποιητικό Αναγνώρισης του Ειδικού
Οδοντιάτρου στην Ορθοδοντική
Οδοντιατρικό Συµβούλιο
2004 m. gegužės 1 d.
14.
Latvija
– „Sertifikāts“ – kompetentas iestādes izsniegts dokuments, kas apliecina, ka persona ir nokārtojusi sertifikācijas eksāmenu ortodontijā (4 pastaba)
– Ārstniecības personas sertifikāts ortodonta apakšspecialitātē (5 pastaba)
Latvijas Ārstu biedrība
2004 m. gegužės 1 d.
15.
Lietuva
1. Rezidentūros pažymėjimas, nurodantis suteiktą gydytojo ortodonto profesinę kvalifikaciją
2. Rezidentūros pažymėjimas (gydytojo ortodonto profesinė kvalifikacija)
Universitetas
2004 m. gegužės 1 d.
16.
Liuksemburgas / Luxembourg
17.
Vengrija /
Magyarország
Fogszabályozás szakorvosa bizonyítvány
Nemzeti Vizsgabizottság
2004 m. gegužės 1 d.
18.
Malta
Ċertifikat ta' speċjalista dentali fl-Ortodonzja
Kumitat ta' Approvazzjoni dwar Speċjalisti
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Bewijs van inschrijving als orthodontist in het Specialistenregister (1 pastaba)
Diploma tandheelkundig specialist (2 pastaba)
Registratiecommissie Tandheelkundige Specialismen (RTS) van de Koninklijke Nederlandse Maatschappij tot bevordering der Tandheelkunde
1980 m. sausio 28 d.
20.
Austrija / Österreich
Abschlussurkunde über die fachzahnärztliche Ausbildung in der Kieferorthopädie
Universität
2023 m. rugsėjo 1 d.
21.
Lenkija / Polska
Dyplom uzyskania tytułu specjalisty w dziedzinie ortodoncji
Centrum Egzaminów Medycznych
2004 m. gegužės 1 d.
22.
Portugalija / Portugal
Título de Especialista em Ortodontia
Ordem dos Médicos Dentistas (OMD)
2008 m. birželio 4 d.
23.
Rumunija / România
Certificatul de specialist în Ortodonţie şi Ortopedie dento-facialǎ
Ministerul Sǎnǎtǎţii
2008 m. gruodžio 17 d.
24.
Slovėnija /
Slovenija
Potrdilo o opravljenem specialističnem izpitu iz čeljustne in zobne ortopedije
1. Ministrstvo za zdravje
2. Zdravniška zbornica Slovenije
2004 m. gegužės 1 d.
25.
Slovakija / Slovensko
Diplom o špecializácii v špecializačnom odbore čeľustná ortopédia
Univerzita
2008 m. gruodžio 17 d.
26.
Suomija /
Suomi /
Finland
Erikoishammaslääkärin tutkinto, hampaiston oikomishoito / Specialtand-läkarexamen, tandreglering (6 pastaba)
Erikoishammaslääkärikoulutus, hampaiston oikomishoito / Specialist tandläkarutbildning, tandreglering (7 pastaba)
Yliopisto
1994 m. sausio 1 d.
27.
Švedija / Sverige
Bevis om specialistkompetens i tandreglering
Socialstyrelsen
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United Kingdom
Certificate of Completion of specialist training in orthodontics (3 pastaba)
Competent authority recognised for this purpose
1980 m. sausio 28 d.
Pastabos:
1. Iki 2020 m. gruodžio 31 d.
2. Nuo 2021 m. sauso 1 d.
3. Išduoti iki 2021 m. sausio 1 d.
4. Iki 2012 m. gruodžio 31 d.
5. Nuo 2013 m. sausio 1 d.
6. Iki 2015 m. sausio 31 d.
7. Nuo 2015 m. vasario 1 d.
2 lentelė. Gydytojų odontologų burnos chirurgijos specializacijos specialistų formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Atskaitos data
1.
Belgija / Belgique /
België /
Belgien
2.
Bulgarija /
България
Свидетелство за призната специалност по „Орална хирургия“
Факултет по дентална медицина към Медицински университет
2007 m. sausio 1 d.
3.
Čekija / Česko
Diplom o specializaci (v oboru orální a maxilofaciální chirurgie)
1. Institut postgraduálního vzdělávání ve zdravotnictví
2. Ministerstvo zdravotnictví
2007 m. liepos 19 d.
4.
Danija /
Danmark
Bevis for tilladelse til at betegne sig som specialtandlæge i i tand-, mund- og kæbekirurgi
Sundhedsstyrelsen
Styrelsen for Patientsikkerhed
1980 m. sausio 28 d.
5.
Vokietija /
Deutschland
Fachzahnärztliche Anerkennung für Oralchirurgie / Mundchirurgie
Landeszahnärztekammer
1980 m. sausio 28 d.
6.
Estija / Eesti
7.
Graikija /
Ελλάς
Τίτλoς Οδovτιατρικής ειδικότητας της
>>> Γvαθoχειρoυργικής (iki 2002 m. gruodžio 31 d.)
Οδοντοφατνιακή Χειρουργική (6 pastaba)
Χειρουργική Στόματος (7 pastaba)
– Περιφέρεια
– Νoµαρχιακή Αυτoδιoίκηση
– Νoµαρχία
– Ελληνική Οδοντιατρική Ομοσπονδία (8 pastaba)
2003 m. sausio 1 d.
8.
Ispanija / España
9.
Prancūzija / France
Diplôme d’études spécialisées de chirurgie orale
Universités
2011 m. kovo 31 d.
10.
Kroatija / Hrvatska
11.
Airija / Ireland
Certificate of specialist dentist in oral surgery
Competent authority recognised for this purpose by the competent minister
1980 m. sausio 28 d.
12.
Italija / Italia
Diploma di specialista in Chirurgia Orale
Università
2005 m. gegužės 21 d.
13.
Kipras /
Κύπρος
Πιστοποιητικό Αναγνώρισης του Ειδικού Οδοντιάτρου στην Στοµατική Χειρουργική
Οδοντιατρικό Συµβούλιο
2004 m. gegužės 1 d.
14.
Latvija
15.
Lietuva
1. Rezidentūros pažymėjimas, nurodantis
suteiktą burnos chirurgo profesinę kvalifikaciją
2. Rezidentūros pažymėjimas (burnos chirurgo profesinė kvalifikacija)
Universitetas
2004 m. gegužės 1 d.
16.
Liuksemburgas / Luxembourg
17.
Vengrija /
Magyarország
Dento-alveoláris sebészet szakorvosa
bizonyítvány
Nemzeti Vizsgabizottság
2004 m. gegužės 1 d.
18.
Malta
Ċertifikat ta' speċjalista dentali fil-Kirurġija
tal-ħalq
Kumitat ta' Approvazzjoni dwar Speċjalisti
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Bewijs van inschrijving als kaakchirurg in het Specialistenregister (1 pastaba)
Diploma tandheelkundig specialist (2 pastaba)
Registratiecommissie Tandheelkundige Specialismen (RTS) van de Koninklijke Nederlandse Maatschappij tot bevordering der Tandheelkunde
1980 m. sausio 28 d.
20.
Austrija/ Österreich
21.
Lenkija /
Polska
Dyplom uzyskania tytułu specjalisty w dziedzinie chirurgii stomatologicznej
Centrum Egzaminów Medycznych
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
Título de Especialista em Cirurgia Oral
Ordem dos Médicos Dentistas (OMD)
2008 m. birželio 4 d.
23.
Rumunija / România
Certificatul de specialist în Chirurgie dento-alveolarǎ
Ministerul Sǎnǎtǎţii
2008 m. gruodžio 17 d.
24.
Slovėnija /
Slovenija
Potrdilo o opravljenem specialističnem izpitu iz oralne kirurgije
1. Ministrstvo za zdravje
2. Zdravniška zbornica Slovenije
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
Diplom o špecializácii v špecializačnom odbore maxilofaciálna chirurgia
Univerzita
2008 m. gruodžio 17 d.
26.
Suomija /
Suomi /
Finland
Erikoishammaslääkärin tutkinto, suu-ja leukakirurgia / Specialtandläkarexamen, oral och maxillofacial kirurgi (4 pastaba)
Erikoishammaslääkärikoulutus, suu- ja leukakirurgia/Specialisttandläkarutbildning, oral och maxillofacial kirurgi (5 pastaba)
Yliopisto
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Bevis om specialistkompetens i i oral kirurgi
Socialstyrelsen
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United Kingdom
Certificate of completion of specialist training in oral surgery (3 pastaba)
Competent authority recognised for this purpose
1980 m. sausio 28 d.
Pastabos:
1. Iki 2020 m. gruodžio 31 d.
2. Nuo 2021 m. sausio 1 d.
3. Išduoti iki 2021 m. sausio 1 d.
4. Iki 2015 m. sausio 31 d.
5. Nuo 2015 m. vasario 1 d.
6. Nuo 2019 m. birželio 19 d. iki 2024 m. vasario 8 d.
7. Nuo 2024 m. vasario 9 d.
8. Nuo 2019 m. birželio 19 d.
3.4. VETERINARIJOS GYDYTOJAS
3.4.1. Veterinarijos gydytojų studijų programa
Studijų, kurias baigus išduodamas veterinarijos gydytojo formalios kvalifikacijos įrodymas, programą sudaro bent jau toliau išvardyti dalykai.
Vienas ar keli šie dalykai gali būti dėstoma kaip kitų kursų dalis arba kartu su kitais kursais.
A. Pagrindiniai dalykai
– Fizika
– Chemija
– Gyvūnų ir ląstelės biologija
– Augalų biologija
– Biomatematika
B. Specifiniai dalykai
a. Pagrindiniai
mokslai:
– Anatomija
(įskaitant
histologiją ir embriologiją)
– Fiziologija
– Biochemija
– Genetika ir molekulinė genetika
– Farmacija, farmakologija ir farmakoterapija (įskaitant atsparumą antimikrobinėms medžiagoms)
– Toksikologija
– Mikrobiologija
– Imunologija
– Epidemiologija
– Profesinė etika
b. Klinikiniai mokslai:
– Akušerija
– Patologija (įskaitant patologinę anatomiją)
– Parazitologija
– Klinikinė medicina
ir chirurgija (įskaitant anesteziologiją)
– Paskaitos apie įvairių naminių gyvūnų, paukščių ir kitų gyvūnų rūšių ligas
– Profilaktinė medicina
–Vaizdinė diagnostika
– Reprodukcija ir reprodukcijos sutrikimai
– Valstybinė veterinarija ir visuomenės sveikata
– Veterinarijos teisės aktai ir teismo medicina
– Terapija
– Propedeutika
c. Gyvūnų auginimas:
– Gyvūnų auginimas
– Gyvūnų šėrimas
– Agronomija
– Kaimo ekonomika
– Gyvulininkystė ir bandos sveikatos valdymas
– Veterinarinė higiena
– Gyvūnų gerovė, etologija ir apsauga
d. Maisto higiena:
– Gyvūnų pašarų ar gyvūninių maisto produktų tikrinimas ir kontrolė
– Maisto higiena, technologijos ir maisto mikrobiologija
– Praktinis darbas (įskaitant praktinį darbą vietose, kur skerdžiami gyvūnai ir gaminami maisto produktai)
Praktinis rengimas gali vykti tam tikrą rengimo laikotarpį, jeigu tai nuolatinės formos studijos, kurias tiesiogiai kontroliuoja kompetentinga institucija ir kurių trukmė […]
Teorinio ir praktinio rengimo paskirstymas įvairių dalykų grupėse gretinamas ir derinamas taip, kad būtų tinkamu būdu įgyjamos žinios ir patirtis, kurios padėtų veterinar […]
3.4.2. Veterinarijos gydytojų formalios kvalifikacijos įrodymai
Lentelė. Veterinarijos gydytojų formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Pažymėjimas, išduotas kartu su kvalifikacijos įrodymu
Atskaitos data
1.
Belgija /
Belgique /
België / Belgien
– Diploma van dierenarts / Diplôme de docteur en médecine vétérinaire
– Médecin vétérinaire (10 pastaba)
– De universiteiten / Les universités
– De bevoegde Examen- commissie van de Vlaamse Gemeenschap / Le Jury compétent d'enseignement de la Communauté française
1980 m. gruodžio 21 d.
2.
Bulgarija /
България
Диплома за висше образование на образователно-квалификационна
степен магистър по специалност Ветеринарна медицина с профе-сионална квалификация Ветери-нарен лекар
– Лесотехнически университет София Факултет Ветеринарна медицина
– Тракийски университет
Стара Загора,
Ветеринарномедицински
факултет
2007 m. sausio 1 d.
3.
Čekija /
Česko
– Diplom o ukončení studia ve studijním programu veterinární lékařství (doktor veterinární medicíny, MVDr.)
– Diplom o ukončení studia ve studijním programu veterinární hygiena a ekologie (doktor veteri-nární medicíny, MVDr.)
Veterinární fakulta univerzity v
České republice
2004 m. gegužės 1 d.
4.
Danija /
Danmark
Bevis for kandidatuddannelsen i veterinærmedicin (cand.med.vet.)
Københavns Universitet
1980 m. gruodžio 21 d.
5.
Vokietija /
Deutschland
– Zeugnis über das Ergebnis des Dritten Abschnitts der Tierärztlichen Prüfung und das Gesamtergebnis der Tierärztlichen Prüfung
– Zeugnis über das Ergebnis der Tierärztlichen Prüfung und das Gesamtergebnis der Tierärztlichen Prüfung
Der Vorsitzende des Prüfungsausschusses für die Tierärztliche Prüfung einer Universität oder Hochschule
1980 m. gruodžio 21 d.
2006 m. sausio 1 d.
6.
Estija / Eesti
Diplom: täitnud veterinaarmeditsiini õppekava
Loomaarstikraad Degree in Veterinary Medicine (DVM)
Eesti Põllumajandusülikool
Eesti Maaülikool
2004 m. gegužės 1 d.
7.
Graikija /
Ελλάς
Πτυχίo Κτηvιατρικής
1. Αριστοτέλειο Πανεπιστήμιο Θεσσαλονίκης
2. Πανεπιστήμιο Θεσσαλία
1981 m. sausio 1 d.
8.
Ispanija /
España
Título de Licenciado en Veterinaria
Título de Graduado / a en Veterinaria
– Ministerio de Educación y Cultura
– El rector de una universidad
– El rector de una Universidad
1986 m. sausio 1 d.
1986 m. sausio 1 d.
9.
Prancūzija /
France
Diplôme d'État de docteur vétérinaire
Ministère chargé de l’enseignement supérieur (Université Paris-Est-Créteil, Université Claude-Bernard Lyon I, Université de Nantes, Université Paul-Sabatier-Toulouse III) […]
1980 m. gruodžio 21 d.
10.
Kroatija /
Hrvatska
Diploma „doktor veterinarske medicine / doktorica veterinarske medicine“
Veterinarski fakultet Sveučilišta u Zagrebu
2013 m. liepos 1 d.
11.
Airija /
Ireland
– Diploma of Bachelor in / of Veterinary Medicine (MVB)
– Diploma of Membership of the Royal College of Veterinary Surgeons (MRCVS)
1980 m. gruodžio 21 d.
12.
Italija / Italia
Diploma di laurea in medicina veterinaria
Università
Diploma di abilitazione all'esercizio della medicina veterinaria
1985 m. sausio 1 d.
13.
Kipras /
Κύπρος
Πιστοποιητικό Εγγραφής Kτηνιάτρου
Πτυχίο Κτηνιατρικής (12 pastaba)
Κτηνιατρικό Συµβούλιο
Πανεπιστήμιο Λευκωσίας
(12 pastaba)
2004 m. gegužės 1 d.
14.
Latvija
Veterinārārsta diploms
Latvijas Lauksaimniecības Universitāte
2004 m. gegužės 1 d.
15.
Lietuva
Aukštojo mokslo diplomas (veterinarijos gydytojo (DVM)
Magistro diplomas (veterinarinės medicinos magistro kvalifikacinis laipsnis ir veterinarijos gydytojo profesinė kvalifikacija)
Veterinarijos mokslų magistro laipsnis ir veterinarijos gydytojo kvalifikacija (15 pastaba)
Lietuvos veterinarijos akademija
Lietuvos sveikatos mokslų universitetas
2004 m. gegužės 1 d.
16.
Liuksemburgas /
Luxembourg
Diplôme d'État de docteur en médecine vétérinaire
Jury d'examen d'État
1980 m. gruodžio 21 d.
17.
Vengrija /
Magyarország
Okleveles állatorvos doktor oklevél (dr. vet)
Felsőoktatási intézmény
2004 m. gegužės 1 d.
18.
Malta
Liċenzja ta' Kirurgu Veterinarju
Master of Science in Veterinary Medicine (13 pastaba)
Kunsill tal-Kirurġi Veterinarji
Malta College of Arts, Science and Technology (MCAST) (13 pastaba)
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Getuigschrift van met goed gevolg afgelegd diergeneeskundig/
veeartsenijkundig examen
Masterdiploma diergeneeskunde / Medicinae Veterinariae / Master’s degree in Veterinary Medicine
(8 pastaba)
Faculteit Diergeneeskunde
1980 m. gruodžio 21 d.
20.
Austrija /
Österreich
– Diplom-Tierarzt
– Magister medicinae veterinariae
Universität
1994 m. sausio 1 d.
21.
Lenkija /
Polska
Dyplom lekarza weterynarii
1. Szkoła Główna Gospodarstwa
Wiejskiego w Warszawie
2. Akademia Rolnicza we Wrocławiu (1 pastaba)
3. Uniwersytet Przyrodniczy we Wrocławiu (2 pastaba)
4. Akademia Rolnicza w Lublinie
(3 pastaba)
5. Uniwersytet Przyrodniczy w Lublinie (4 pastaba)
6. Uniwersytet Warmińsko- Mazurski w Olsztynie
7. Uniwersytet Przyrodniczy w Poznaniu (6 pastaba)
8. Uniwersytet Rolniczy im. Hugona Kołłątaja w Krakowie oraz Uniwersytet Jagielloński w Krakowie (7 pastaba)
9. Uniwersytet Mikołaja Kopernika w Toruniu (11 pastaba)
10. Uniwersytet Rolniczy im. H. Kołłątaja w Krakowie (14 pastaba)
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
– Carta de curso de licenciatura em medicina veterinária
– Carta de mestrado integrado em medicina veterinária
Universidade
1986 m. sausio 1 d.
23.
Rumunija /
România
Diplomă de licenţă de doctor medic veterinar
Diplomă de licenţă și master de doctor medic veterinar
Universităţi
Ministerul Educatiei Nationale
(5 pastaba)
2007 m. sausio 1 d.
24.
Slovėnija /
Slovenija
Diploma, s katero se podeljuje strokovni naslov „doktor veterinarske medicine / doktorica veterinarske medicine“
Univerza
Spričevalo o opravljenem državnem izpitu s področja veterinarstva
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
Vysokoškolský diplom o udelení akademického titulu „doktor veterinárskeho lekárstva“ („MVDr.“)
Univerzita
2004 m. gegužės 1 d.
26.
Suomija /
Suomi / Finland
Eläinlääketieteen lisensiaatin tutkinto / Veterinärmedicine licentiatexamen
Yliopisto
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Veterinärexamen
Sveriges Lantbruksuniversitet
1994 m. sausio 1 d.
28.
Jungtinė
Karalystė /
United
Kingdom
1. Bachelor of Veterinary Science
(BVSc) (9 pastaba)
2. Bachelor of Veterinary Science
(BVSc) (9 pastaba)
3. Bachelor of Veterinary Medicine
(Vet MB) (9 pastaba)
4. Bachelor of Veterinary Medicine and Surgery (BVM&S) (9 pastaba)
5. Bachelor of Veterinary Medicine and Surgery (BVMS) (9 pastaba)
6. Bachelor of Veterinary Medicine
(BvetMed) (9 pastaba)
7. Bachelor of Veterinary Medicine and Bachelor of Veterinary Surgery (B.V.M., B.V.S., B.V.S.)) (9 pastaba)
1. University of Bristol
2. University of Liverpool
3. University of Cambridge
4. University of Edinburgh
5. University of Glasgow
6. University of London
7. University of Nottingham
1980 m. gruodžio 21 d.
Pastabos:
>>> 1. Galioja iki 2006 m. lapkričio 22 d.
2. Nuo 2006 m. lapkričio 23 d.
3. Galioja iki 2008 m. balandžio 10 d.
4. Nuo 2008 m. balandžio 11 d.
5. Nuo 2011 m. sausio 10 d.
6. Nuo 2011 m. spalio 1 d.
7. Galioja nuo 2012 m. spalio 1 d. iki 2024 m. balandžio 23 d.
8. Nuo 2012 m. gruodžio 31 d.
9. Išduoti iki 2021 m. sausio 1 d.
10. Nuo 2023–2024 m.
11. Nuo 2018–2019 m.
12. Nuo 2022 m. spalio 24 d.
13. Nuo 2024 m. birželio 11 d.
14. Nuo 2019 m. spalio 1 d.
15. Nuo 2017–2018 m.
16. Université de Rouen and École vétérinaire UniLaSalle de Rouen - Institut polytechnique UniLaSalle: nuo 2022–2023 m.
3.5. AKUŠERIS
3.5.1. Akušerių studijų ar mokymo programa (I ir II rengimo tipai)
Studijų ar mokymo programą, siekiant gauti akušerio formalios kvalifikacijos įrodymą, sudaro šios dvi dalys:
A. Teorinis ir techninis rengimas
a. Bendrieji dalykai
– Anatomijos ir fiziologijos pagrindai
– Patologijos pagrindai
– Bakteriologijos, virusologijos ir parazitologijos pagrindai
– Biofizikos, biochemijos ir radiologijos pagrindai
– Pediatrija, ypač susijusi su naujagimiais
– Higiena, švietimas sveikatos srityje, profilaktinė medicina, ankstyvoji ligų diagnostika
– Sociologijos ir sociomedicinos pagrindai
– Farmakologijos pagrindai
– Psichologija
– Mokymo principai ir metodai
– Sveikatos ir socialinės teisės aktai bei sveikatos apsaugos organizavimas
– Profesinė etika ir profesinės teisės aktai
– Seksualinis auklėjimas ir šeimos planavimas
– Motinos ir vaiko teisinė apsauga
b. Akušerių veiklai būdingi dalykai
– Anatomija ir fiziologija
– Embriologija ir embriono vystymasis
– Nėštumas, vaiko gimimas ir laikotarpis po gimdymo
– Ginekologija ir akušerinė patologija
– Pasirengimas vaiko gimimui ir tėvystei (motinystei), įskaitant psichologinius aspektus
– Pasirengimas gimdymui (įskaitant žinias ir techninės įrangos naudojimą akušerijoje)
– Skausmo šalinimas, anestezija ir gaivinimas
– Naujagimio fiziologija ir patologija
– Rūpinimasis naujagimiu ir jo priežiūra
– Psichologiniai ir socialiniai veiksniai
B. Praktinis ir klinikinis rengimas
Turi būti mokoma, atitinkamai prižiūrint:
– Patarimai nėščioms moterims, įskaitant ne mažiau kaip 100 nėščiųjų sveikatos patikrinimų.
– Rūpinimasis ne mažiau kaip 40 nėščių moterų ir jų priežiūra.
– Studento dalyvavimas, priimant ne mažiau kaip 40 gimdymų; jeigu tai neįmanoma dėl gimdančių moterų trūkumo, šis skaičius gali būti sumažintas iki 30, jeigu studentas vė […]
– Aktyvi pagalba dalyvaujant gimdymuose esant sėdmeninei pirmeigai. Jeigu tai neįmanoma, kadangi nebuvo gimdymų sėdmenine pirmeiga, galima imituojamosios situacijos prakt […]
– Patirtis taikant epiziotomiją ir užsiuvant žaizdą. Teorinis instruktažas ir klinikinė praktika. Užsiuvimo praktiką sudaro žaizdos po epiziotomijos ir paprasto tarpvietė […]
– Rūpinimasis 40 moterų, esant rizikingam jų nėštumui, gimdymo metu arba po gimdymo ir jų priežiūra.
– Rūpinimasis ne mažiau kaip 100 moterų po gimdymo ir sveikų naujagimių bei jų priežiūra (įskaitant patikrinimus).
– Stebėjimas ir rūpinimasis naujagimiais, kuriems reikia specialaus dėmesio, įskaitant gimusius per anksti, per vėlai, per mažo svorio ir sergančius kūdikius.
– Rūpinimasis moterimis patologiniais ginekologijos ir akušerijos atvejais.
– Susipažinimas su medicinine priežiūra ir chirurgija. Teorinis instruktažas ir klinikinė praktika.
Teorinis ir praktinis rengimas (rengimo programos A dalis) paskirstomas ir derinamas su klinikiniu rengimu (tos pačios programos B dalis) taip, kad būtų tinkamu būdu įgyj […]
Klinikinis instruktažas atliekamas vadovaujantis kvalifikacijos tobulinimo kursų neatsitraukiant nuo darbo forma ligoninių skyriuose ar kitose kompetentingų institucijų p […]
2
3.5.2. Akušerių formalios kvalifikacijos įrodymai
Lentelė. Akušerių formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Profesinis vardas
Atskaitos data
1.
Belgija /
Belgique /
België /
Belgien
Diploma van vroedvrouw / Diplôme d'accoucheuse
Bachelier sage-femme
(10 pastaba)
– De erkende opleidingsinstituten / Les établissements d'enseignement
– De bevoegde Examencommissie van de Vlaamse Gemeenschap / Le Jury compétent d'enseignement de la Communauté française
Vroedvrouw /
Accoucheuse
Sage-femme
(10 pastaba)
1983 m.
sausio 23 d.
2.
Bulgarija /
България
Диплома за висше образование на образователно-квалификационна степен „Бакалавър“ с професионална квалификация „Акушерка“
Университет
Акушеркa
2007 m.
sausio 1 d.
3.
Čekija /
Česko
1. Diplom o ukončení studia ve studijním programu ošetřovatelstvíve studijním oboru porodní asistentka (bakalář, Bc.)
2. Diplom o ukončení studia ve studijním programu porodní asistence ve studijním oboru porodní asistentka (bakalář, Bc.)
3. Diplom o ukončení studia ve studijním oboru diplomovaná porodní asistentka (diplomovaný specialista, DiS.)
1. Vysoká škola zřízená nebo uznaná státem
2. Vyšší odborná škola zřízená nebo uznaná státem
3. Vyšší odborná škola zřízená nebo uznaná státem
Porodní asistentka
2004 m.
gegužės 1 d.
4.
Danija / Danmark
Bevis for uddannelsen til professionsbachelor i jordemoderkundskab
Professionshøjskole
Jordemoder
1983 m. sausio 23 d.
5.
Vokietija /
Deutschland
Zeugnis über die staatliche Prüfung für Hebammen und Entbindungspfleger
Zeugnis über die staatliche Prüfung der hochschulischen Hebammenausbildung (14 pastaba)
Staatlicher
Prüfungsausschuss
Hochschule (14 pastaba)
– Hebamme
– Entbindungspfleger
1983 m. sausio 23 d.
6.
Estija / Eesti
Diplom ämmaemanda erialal
Ämmaemanda diplom
– Tallinna Meditsiinikool
– Tartu Meditsiinikool
– Tallinna Tervishoiu Kõrgkool
– Tartu Tervishoiu Kõrgkool
Ämmaemand
2004 m. gegužės 1 d.
7.
Graikija /
Ελλάς
1. Πτυχίο Τµήµατος Μαιευτικής Τεχνολογικών Εκπαιδευτικών Ιδρυµάτων (Τ.Ε.Ι.)
2. Πτυχίο του Τµήµατος Μαιών της Ανωτέρας Σχολής Στελεχών Υγείας
και Κοινων. Πρόνοιας
(ΚΑΤΕΕ)
3. Πτυχίο Μαίας Ανωτέρας Σχολής Μαιών
1. Τεχνολογικά Εκπαιδευτικά
Ιδρύµατα (Τ.Ε.Ι.)
2. ΚΑΤΕΕ Υπουργείου Εθνικής
Παιδείας και Θρησκευµάτων
3. Υπουργείο Υγείας και Πρόνοιας
– Μαία
– Μαιευτής
1983 m. sausio 23 d.
8.
Ispanija /
España
– Título de Matrona
– Título de asistente obstétrico (matrona)
– Título de Enfermería obstétrica- ginecológica
– Ministerio competente en el ámbito de la Educación/Universidades
– Ministerio competente en el ámbito de la Sanidad (11pastaba)
– Matrona
– Asistente obstétrico
1986 m. sausio 1 d.
9.
Prancūzija /
France
Diplôme de d’Etat sage-femme
L'État
Université
Sage-femme
1983 m. sausio 23 d.
10.
Kroatija /
Hrvatska
Svjedodžba „prvostupnik (baccalaureus) primaljstva / sveučilišna prvostupnica (baccalaurea) primaljstva“
– Medicinski fakulteti Sveučilišta u Republici Hrvatskoj
– Sveučilišta u Republici Hrvatskoj
– Veleučilišta i visoke škole u Republici Hrvatskoj
Prvostupnik (baccalaureus) Primaljstva /
Prvostupnica (baccalaurea) primaljstva
2013 m. liepos 1 d.
11.
Airija / Ireland
1. Certificate in Midwifery
(1 pastaba)
2. B.Sc. in Midwifery approved by the NMBI (2 pastaba)
3. Higher / Post-graduate Diploma in Midwifery approved by the NMBI (2 pastaba)
1. An Bórd Altranais (The Nursing Board) [up to 1.10.2012];
Bórd Altranais agus Cnáimhseachais na hEireann (The Nursing and Midwifery Board of Ireland, NMBI) [from 2.10.2012].
2. A third-level Institution delivering a Midwifery education programme approved by the NMBI
3. Third-level Institution delivering Higher / Post-graduate Diploma in Midwifery approved by the NMBI
Registred Midwife (RM)
1983 m. sausio 23 d.
12.
Italija / Italia
1. Diploma d'ostetrica (4 pastaba)
2. Laurea in ostetricia (5 pastaba)
1. Scuole riconosciute dallo Stato (4 pastaba)
2. Università (5 pastaba)
Ostetrica (4 pastaba)
1983 m. sausio 23 d.
13.
Kipras /
Κύπρος
1. ∆ίπλωµα στο µεταβασικό πρόγραµµα Μαιευτικής
2. Μεταπτυχιακο
Μαιευτικησ (9 pastaba)
– Νοσηλευτική Σχολή
– Τεχνολογίκο Πανεπισ τήμιο Κύπρου (9 pastaba)
Εγγεγραµµένη Μαία
2004 m. gegužės 1 d.
14.
Latvija
Diploms par vecmātes kvalifikācijas iegūšanu
Pirmā līmeņa profesionālās augstākās izglītības diploms par vecmātes kvalifikācijas iegūšanu (13 pastaba)
Profesionālā bakalaura diploms par galvenās vecmātes kvalifikācijas iegūšanu (12 pastaba)
Māsu skolas
Medicīnas koledža (13 pastaba)
Universitātes tipa augstskola Universitātes (12 pastaba)
Vecmāte
2004 m. gegužės 1 d.
15.
Lietuva
1. Aukštojo mokslo diplomas, nurodantis suteiktą bendrosios praktikos slaugytojo profesinę kvalifikaciją, ir profesinės kvalifikacijos pažymėjimas, nurodantis suteiktą ak […]
– Pažymėjimas, liudijantis akušerio profesinę praktiką
2. Aukštojo mokslo diplomas
(neuniversitetinės studijos), nurodantis suteiktą bendrosios praktikos slaugytojo profesinę kvalifikaciją, ir profesinės kvalifikacijos pažymėjimas, nurodantis suteiktą a […]
– Pažymėjimas, liudijantis akušerio profesinę praktiką
3. Aukštojo mokslo diplomas (neuniversitetinės studijos), nurodantis suteiktą akušerio profesinę kvalifikaciją
4. Bakalauro diplomas (slaugos bakalauro kvalifikacinis laipsnis ir bendrosios praktikos slaugytojo profesinė kvalifikacija) ir profesinės kvalifikacijos pažymėjimas (aku […]
5. Profesinio bakalauro diplomas (slaugos profesinio bakalauro kvalifikacinis laipsnis ir bendrosios praktikos slaugytojo profesinė kvalifikacija) ir profesinės kvalifika […]
6. Profesinio bakalauro diplomas (akušerijos profesinio bakalauro kvalifikacinis laipsnis ir akušerio profesinė kvalifikacija)
1. Universitetas
2. Kolegija
3. Kolegija
4. Universitetas
5. Kolegija
6. Kolegija
Akušeris
2004 m. gegužės 1 d.
16.
Liuksemburgas /
Luxembourg
Diplôme de sage-femme
(6 pastaba)
Brevet de Technicien
Supérieur - Spécialité: Sage-femme (7 pastaba)
Ministère de l'éducation nationale, de la formation professionnelle et des sports
Lycée Technique pour Professions de Santé
Sage-femme
1983 m. sausio 23 d.
17.
Vengrija /
Magyarország
1. Szülésznő bizonyítvány
2. Szülésznő oklevél
1. Iskola / főiskola
2. Felsőoktatási intézmény
Szülésznő
2004 m. gegužės 1 d.
18.
Malta
Lawrja jew diploma fl-Istudji tal-Qwiebel
Universita´ ta' Malta
Qabla
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Diploma van verloskundige
Door het Ministerie van Volksgezondheid, Welzijn en Sport erkende opleidings-instellingen
Verloskundige
1983 m. sausio 23 d.
20.
Austrija /
Österreich
1. Hebammen-Diplom
2. Diplom über den Abschluss des Fachhochschul-Bachelorstudiengangs „Hebamme“
1. – Hebammenakademie
– Bundeshebam-menlehranstalt
2. Fachhochschulrat
Hebamme
1994 m. sausio 1 d.
21.
Lenkija /
Polska
– Dyplomukończenia studiów wyższych na kierunku położnictwo z tytułem „magister położnictwa“
– Dyplom ukończenia studiów wyższych zawodowych na kierunku / specjalności położnictwo z tytułem „licencjat położnictwa“
Instytucja prowadząca kształcenie na poziomie wyższym uznana przez właściwe władze
(Aukštojo mokslo institucija pripažinta kompetentingos institucijos)
Położna
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
1. Diploma / Carta de Curso de especialização em enfermagem de saúde materna e obstétrica
2. Diploma / carta de curso de estudos superiores especializados em enfermagem de saúde materna e obstétrica
3. Diploma (do curso de pós-licenciatura) de especialização em enfermagem de saúde materna e obstétrica
4. Diploma do Curso de Mestrado em Enfermagem de Saúde Materna e Obstétrica
1. Ecolas de Enfermagem
2. Escolas Superiores de Enfermagem
3. – Escolas Superiores de Enfermagem
– Escolas Superiores de Saúde
4. – Escolas Superiores de Enfermagem
– Escolas Superiores de Saúde
Enfermeiro especialista em enfermagem de saúde materna e obstétrica
1986 m. sausio 1 d.
23.
Rumunija /
România
Diplomă de licenţă de moaşă
Universităţi
Moaşă
2007 m. sausio 1 d.
24.
Slovėnija /
Slovenija
Diploma, s katero se podeljuje strokovni naslov „diplomirana babica / diplomirani babičar“
1. Univerza
2. Visoka strokovna šola
diplomirana babica / diplomirani babičar
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
1. DIPLOM pôrodná asistencia „bakalár“ („Bc.“)
2. DIPLOM diplomovaná pôrodná asistentka
1. Vysoká škola / Univerzita
2. Stredná zdravotnícka škola
Pôrodná asistentka
2004 m. gegužės 1 d.
26.
Suomija /
Suomi / Finland
1. Kätilön tutkinto /
Barnmorskeexamen
2. Sosiaali- ja terveysalan ammattikorkeakoulututkinto, kätilö (AMK) / Yrkeshögs-koleexamen inom hälsovård och det sociala området, barnmorska (YH)
1. Terveydenhuoltoop-pilaitokset /
Hälsovårdsläroanstalter
2. Ammattikorkeakoulut /
Yrkeshögskolor
Kätilö / Barnmorska
1994 m. sausio 1 d.
27.
Švedija /
Sverige
Barnmorskeexamen
Universitet eller högskola
Barnmorska
1994 m. sausio 1 d.
28.
Jungtinė Karalystė /
United
Kingdom
A qualification approved by the Nursing and Midwifery Council or its predecessor bodies as attesting to the completion of training as required for midwives by Article 40  […]
register (3 pastaba ) (8 pastaba)
Education institution approved by the Nursing and Midwifery Council or its predecessor bodies
Registered Midwife
1983 m. sausio 23 d.
Pastabos:
1. Šį formalios kvalifikacijos įrodymą įgijusio asmens kvalifikacija pripažįstama vadovaujantis automatinio profesinės kvalifikacijos pripažinimo principu, jei formalios  […]
2. Ši informacija apie formalios kvalifikacijos įrodymą buvo įtraukta siekiant užtikrinti, kad Airijoje studijas baigusių asmenų kvalifikacija būtų pripažįstama vadovauja […]
3. Ši informacija apie formalios kvalifikacijos įrodymą buvo įtraukta siekiant užtikrinti, kad Jungtinėje Karalystėje studijas baigusių asmenų kvalifikacija būtų pripažįs […]
4. Galioja iki 2001 m.
5. Nuo 2001–2002 m.
6. Iki 2012 m. rugsėjo 14 d.
7. Nuo 2012 m. rugsėjo 15 d.
8. Išduoti iki 2021 m. sausio 1 d.
9. Nuo 2016 m. rusėjo 1 d.
10. Nuo 2016 m. rugsėjo 14 d.
11. Nuo 2022 m. sausio 1 d.
12. Nuo 2008 m. rugsėjo 1 d.
13. Nuo 2005 m. rugsėjo 1 d.
14. Nuo 2020 m. sausio 1 d.
3.6. VAISTININKAS
3.6.1. Vaistininkų studijų programos dalykai
– Augalų ir gyvūnų biologija
– Fizika
– Bendroji ir neorganinė chemija
– Organinė chemija
– Analitinė chemija
– Farmacinė chemija, įskaitant vaistinių preparatų analizę
– Bendroji ir taikomoji biochemija (medicininė)
– Anatomija, fiziologija, patologija ir patofiziologija; medicinos terminologija
– Mikrobiologija
– Farmakologija ir farmakoterapija
– Vaistų technologija
– Biologinių vaistų technologija
– Toksikologija
– Farmakognozija
– Genetika ir farmakogenomika
– Imunologija
– Klinikinė farmacija
– Farmacinė rūpyba
– Socialinė farmacija
– Visuomenės sveikata, įskaitant epidemiologiją
– Farmacijos praktika
– Farmakoekonomika
– Teisės aktai ir, jeigu reikia, profesinė etika
Kiekvieno dėstomojo dalyko teorinio ir praktinio rengimo santykis yra toks, kad būtų skiriama pakankamai dėmesio teorijai, siekiant išlaikyti universitetinio mokymo lygį.
3.6.2. Vaistininkų formalios kvalifikacijos įrodymai
Lentelė. Vaistininkų formalios kvalifikacijos įrodymų pavadinimai
Eil. Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Pažymėjimas, išduotas kartu su kvalifikacijos įrodymu
Atskaitos data
1.
Belgija /
België /
Belgique / Belgien
Diploma van apotheker / Diplôme de pharmacien
Master en sciences pharmaceutiques (8 pastaba)
– De universiteiten / Les universities
– De bevoegde Examencommissie van de Vlaamse Gemeenschap / Le Jury compétent d’enseignement de la Communauté française
1987 m. spalio 1 d.
2.
Bulgarija /
България
Диплома за висше образование на образователно-квалификационна степен „Магистър“ по „Фармация“ с професионална квалификация „Магистър-фармацевт“
Университет
2007 m. sausio 1 d.
3.
Čekija /
Česká republika
Diplom o ukončení studia ve studijním programu farmacie (magistr, Mgr.)
Farmaceutická fakulta univerzity v
České republice
2004 m. gegužės 1 d.
4.
Danija / Danmark
Bevis for kandidatuddannelsen i farmaci (cand.pharm.)
Bevis for kandidatuddannelsen i farmaci (cand.pharm.)
Det Farmaceutiske Fakultet, Københavns Universitet
Syddansk Universitet
1987 m. spalio 1 d.
5.
Vokietija /
Deutschland
Zeugnis über die Staatliche
Pharmazeutische Prüfung
Zuständige Behörden
1987 m. spalio 1 d.
6.
Estija / Eesti
Diplom proviisori õppekava läbimisest
Farmaatsiamagister Master of Science in Pharmacy (MSc)
Tartu Ülikool
2004 m. gegužės 1 d.
7.
Graikija / Ελλάς
Άδεια άσκησης φαρμακευτικού επαγγέλματος
– Περιφέρεια
– Νομαρχιακή Αυτοδιοίκηση
1987 m. spalio 1 d.
8.
Ispanija / España
Título de Licenciado en Farmacia
Título de Graduado/a en Farmacia
– Ministerio de Educación y Cultura
– El rector de una universidad
– El rector de una Universidad
1987 m. spalio 1 d.
1986 m. sausio 1 d.
9.
Prancūzija /
France
– Diplôme d'État de pharmacien
– Diplôme d'État de docteur en pharmacie
Universités
1987 m. spalio 1 d.
10.
Kroatija /
Hrvatska
Diploma „magistar farmacije/magistra farmacije“
– Farmaceutsko-biokemijski fakultet Sveučilišta u Zagrebu
– Medicinski fakultet Sveučilišta u Splitu
– Kemijsko-tehnološki fakultet Sveučilišta u Splitu
2013 m. liepos 1 d.
11.
Airija / Ireland
1. Certificate of Registered Pharmaceutical Chemist (1 pastaba)
Certificate of Registration as a Pharmacist (1 pastaba)
2. A degree in Pharmacy recognised by the Pharmaceutical Society of Ireland (2 pastaba)
1. Cumann Cógaiseoirí na hEireann
(Pharmaceutical Society of Ireland)
2. Universities delivering degrees in pharmacy recognised by the Pharmaceutical Society of Ireland
2. Notification from the Pharmaceutical Society of Ireland that the person named therein is the holder of a qualification appropriate for practicing as a pharmacist
1987 m. spalio 1 d.
12.
Italija / Italia
Diploma o certificato di abilitazione all'esercizio della professione di farmacista ottenuto in seguito ad un esame di Stato
Università
1993 m. lapkričio 1 d.
13.
Kipras / Κύπρος
Πτυχίο Φαρμακευτικής
Ενιαίος και Αδιάσπαστος Τίτλος Σπουδών Μεταπτυχιακού Επιπέδου στη Φαρμακευτική (10 pastaba)
Πανεπιστήμιο Fredck
Πανεπιστήμιο Λευκωσίας
Ευρωπαϊκό Πανεπιστήμιο Κύπρου
Βεβαίωση Επιτυχίας στις εξετάσεις για την Εγγραφή Φαρμακοποιού
2004 m. gegužės 1 d.
14.
Latvija
Farmaceita diploms
Veselības zinātņu maģistra grāds farmācijā
Universitātes tipa augstskola
Universitāte
2004 m. gegužės 1 d.
15.
Lietuva
1. Aukštojo mokslo diplomas, nurodantis suteiktą vaistininko profesinę kvalifikaciją
2. Magistro diplomas (farmacijos magistro kvalifikacinis laipsnis ir vaistininko profesinė kvalifikacija)
3. Magistro diplomas (sveikatos mokslų magistro laipsnis ir vaistininko kvalifikacija) (9 pastaba)
4. Magistro diplomas (sveikatos mokslų magistro laipsnis ir vaistininko profesinė kvalifikacija) (9 pastaba)
Universitetas
2004 m. gegužės 1 d.
16.
Liuksemburgas /
Luxembourg
Diplôme d'État de pharmacien
Jury d'examen d'État,+ visa du ministre de l'éducation nationale
1987 m. spalio 1 d.
17.
Vengrija /
Magyarország
Okleveles gyógyszerész oklevél
(magister pharmaciae, abbrev: mag. Pharm)
Egyetem
2004 m. gegužės 1 d.
18.
Malta
Lawrja fil-farmaċija
Universita´ ta' Malta
2004 m. gegužės 1 d.
19.
Nyderlandai /
Nederland
Getuigschrift van met goed gevolg afgelegd apothekersexamen
Master of Science Farmacie (6 pastaba)
Faculteit Farmacie
1987 m. spalio 1 d.
20.
Austrija /
Österreich
Staatliches Apothekerdiplom
Österreichische Apothekerkammer
1994 m. spalio 1 d.
21.
Lenkija / Polska
Dyplom ukończenia studiów wyższych na kierunku farmacja z tytułem „magister farmacji“
Szkoły wyższe
2004 m. gegužės 1 d.
22.
Portugalija /
Portugal
1. Licenciatura em Farmácia
2. Carta de cursode licenciatura em Ciências Farmacêuticas
3. Mestrado Integrado em Ciências Farmacêuticas
Instituição de Ensino Superior Universitário
1987 m. spalio 1 d.
23.
Rumunija /
România
Diplomă de licenţă de farmacist
Diploma de licență și master (5 pastaba)
Universităţi
Ministerul Educației Nationale
2007 m. sausio 1 d.
24.
Slovėnija /
Slovenija
Diploma, s katero se podeljuje strokovni naziv „magister farmacije / magistra farmacije“
Univerza
Potrdilo o opravljenem strokovnem izpitu za poklic magister farmacije / magistra farmacije
2004 m. gegužės 1 d.
25.
Slovakija /
Slovensko
DIPLOM farmácia magister („Mgr.“)
Univerzita
2004 m. gegužės 1 d.
26.
Suomija /
Suomi / Finland
Proviisorin tutkinto / Provisorexamen
Yliopisto
1994 m. spalio 1 d.
27.
Švedija / Sverige
Apotekarexamen
Universitet och högskolor
1994 m. spalio 1 d.
28.
Jungtinė
Karalystė /
United
Kingdom
1. Certificate of Registered Pharmacist (3, 7 pastabos)
2. A degree in pharmacy approved by either the General Pharmaceutical Council (formerly Royal Pharmaceutical Society of Great Britain) or the Pharmaceutical Society of No […]
Universities delivering pharmacy degrees approved by the General Pharmaceutical Council (formerly Royal Pharmaceutical Society of Great Britain) or the Pharmaceutical Soc […]
Notification from the General Pharmaceutical Council or Pharmaceutical Society of Northern Ireland confirming successful completion of the approved pharmacy degree, 12 mo […]
1987 m. spalio 1 d.
Pastabos:
1. Šį formalios kvalifikacijos įrodymą įgijusio asmens kvalifikacija pripažįstama vadovaujantis automatinio profesinės kvalifikacijos pripažinimo principu, jei formalios  […]
2. Ši informacija apie formalios kvalifikacijos įrodymą buvo įtraukta siekiant užtikrinti, kad Airijoje studijas baigusių asmenų kvalifikacija būtų pripažįstama vadovauja […]
3. Šį formalios kvalifikacijos įrodymą įgijusio asmens kvalifikacija pripažįstama vadovaujantis automatinio profesinės kvalifikacijos pripažinimo principu, jei formalios  […]
4. Ši informacija apie formalios kvalifikacijos įrodymą buvo įtraukta siekiant užtikrinti, kad Jungtinėje Karalystėje studijas baigusių asmenų kvalifikacija būtų pripažįs […]
5. Nuo 2011 m. sausio 10 d.
6. Nuo 2002 m. rugsėjo 1 d.
7. Išduoti iki 2021 m. sausio 1 d.
8. Nuo 2023–2024 m.
9. Nuo 2017–2018 m.
10. Nuo 2022–2023 m.
3.7. ARCHITEKTAS
3.7.1. Vadovaujantis šio įstatymo 44 straipsniu, pripažinti architektų formalios kvalifikacijos įrodymai
Lentelė. Architektų formalios kvalifikacijos įrodymų pavadinimai
Eil. Nr.
Valstybė
Formalios kvalifikacijos įrodymas
Kvalifikacijos įrodymą išduodanti institucija
Pažymėjimas, išduotas kartu su kvalifikacijos įrodymu
Atskaitos akademiniai metai
1.
Belgija Belgique /
België /
Belgien
1. Architect / Architecte
2. Burgelijke ingenieur-architect / Ingénieur Civil Architecte
3. Burgerlijk Ingenieur- Architect (Ir. Arch.)
4. Master en architecture
5. Master en architecture, à finalité spécialisée
6. Master en architecture, à finalité spécialisée (Art de bâtir et Urbanisme)
7. Master en architecture, à finalité spécialisée en art de bâtir
8. Master en architecture, à finalité spécialisée en urbanisme
9. Master en ingénieur civil architecte, à finalité spécialisée
10. Master Ingénieur Civil Architecte, à finalité spécialisée
11. Master en ingénieur civil architecte, à fina lité spécialisée / approfondie
12. Master of Science in Architectural Engineering
13. Master of Science in de architectuur
– Nationale hogescholen voor architectuur / Ecoles nationales supérieures d’architecture
– Hogere architectuurinstituten / Instituts supérieurs d’architecture
(iki 2007–2008 m.)
– Provinciaal Hoger Instituut voor
Architectuur te Hasselt/ Ecole provinciale supérieure d’architecture de Hasselt
– Koninklijke Academies voor Schone Kunsten/ Académies royales des Beaux-Arts
– Sint-Lucasscholen / Ecoles Saint-Luc
– Faculteiten Toegepaste Wetenschappen van de Universiteiten / Facultés des sciences appliquées des universités (iki 2007–2008 m.)
– Faculté Polytechnique“ van Mons (iki 2007–2008 m.)
– Katholieke Universiteit Leuven, faculteit ingenieurswetenschappen (iki 2007–2008 m.)
– Vrije Universiteit Brussel, faculteit ingenieurswetenschappen
– Instituts Supérieurs d’architecture (iki 2009–2010 m.)
– Université de Liège (nuo 2010–2011 m. iki 2011–2012 m.)
– Faculté d’architecture et d’urbanisme de l’Université de Mons (nuo 2010–2011 m. iki 2015–2016 m.)
– Faculté d’Architecture, d’ingénierie architecturale, d’urbanisme de l’Université Catholique de Louvain (nuo 2010–2011 m.)
– Faculté d’architecture La Cambre-Horta de l’Université Libre de Bruxelles (nuo 2010–2011 m.)
– Université de Liège
– Faculté d’architecture et d’urbanisme de l’Université de Mons
– Faculté d’architecture et d’urbanisme de l’Université de Mons
– Ecole Polytechnique de Louvain de l’Université Catholique de Louvain (iki 2009–2010 m.)
– Faculté d’Architecture, d’ingénierie architecturale, d’urbanisme de l’Université Catholique de Louvain (nuo 2010–2011 m.)
– Faculté Polytechnique de Mons
– Université de Mons, Faculté Polytechnique (nuo 2009–2010 m.)
– Faculté des Sciences appliquées de l’Université de Liège
– Vrije Universiteit Brussel (VUB) / Université Libre de
Bruxelles (ULB)
Universiteit Antwerpen
Certificat de stage délivré par l’Ordre des Architectes / Stagege tuigschrift afgeleverdp door de Orde van Architecten
1988–1989 m.
2004–2005 m.
2008–2009 m.
2012–2013 m.
2016–2017 m.
2016–2017 m.
2008–2009 m.
2008–2009 m.
2008–2009 m.
2021–2022 m.
2013–2014 m.
2.
Bulgarija /
България
Магистър-Специалност aрхитектура
Диплома на архитект
– Университет по архитектура, строи телство и геодезия – София, Архитектурен факултет
– Варненски свободен университет
„Черноризец Храбър“, Варна, Архитектурен факултет
– Висше строително училище „Любен Каравелов“, Архитектурен факултет
– Нов Български Университет
Свидетелство, издадено от компетентната Камара на архитектите, удостоверяващо изпълнението на предпоставките, необходими за регистрация като архитект с пълна проектантска […]
Свидетелство, издадено от компетентната Камара на архитектите, удостоверяващо изпълнението на предпоставките, необходими за регитрация като архитект с пълна проектантска  […]
2010–2011 m.
2007–2008 m.
2009–2010 m.
2016–2017 m.
3.
Čekija / Česko
Architektura a urbanismus
Inženýr architekt (Ing.Arch.)
Magistr umění v oboru architektura (MgA.)
Magistr umění v oboru Architektonická tvorba, MgA
Master of Architecture and Urbanism, Ing.arch.
– Fakulta architektury, České vysoké učení technické (ČVUT) v Praze
– Vysoké učení technické v Brně, Fakulta architektury
– Technická univerzita v Liberci, Fakulta umění a architektury
– Vysoká škola umělecko průmyslová v Praze
– Akademie výtvarných umění v Praze
– Architectural Institute in Prague (ARCHIP)
Osvědčení o splnění kvalifikačních požadavků pro samostatný výkon profese architekta vydané Českou komorou architektů
2007–2008 m.
2007–2008 m.
2015–2016 m.
4.
Danija /
Danmark
Bevis for kandidatuddan nelsen i arkitektur (cand.arch.)
– Det Kongelige Danske Kunstakademis Skoler for Arkitektur, Design og Konservering (18 pastaba)
– Arkitektskolen Aarhus (19 pastaba)
1988–1989 m.
5.
Vokietija / Deutschland
Diplom-Ingenieur,
Diplom-Ingenieur Univ.
Diplom-Ingenieur, Diplom-Ingenieur FH
Master of Arts – M.A.
Master of Arts (in Kombi nation mit einem Bachelo rabschluss in Architektur)
Master of Engineering (in Kombination mit einem Bachelorabschluss in Engineering)
Bachelor of Arts - B.A.
Bachelor of Sciences (B.Sc.)
Bachelor of Engineering (B.Eng.)
Master of Science
Master of Science in Architektur
Master of Science (M.Sc.) in Kombination mit dem Bachelor of Science (B.Sc.)
– Universitäten (Architektur / Hochbau)
– Technische Hochschulen (Architektur / Hochbau)
– Technische Universitäten (Architektur / Hochbau)
– Universitäten-Gesamthochschulen
(Architektur / Hochbau)
– Hochschulen für bildende Künste
– Hochschulen für Künste
– Fachhochschulen (Architektur / Hochbau)
– Universitäten-Gesamthochschulen
(Architektur / Hochbau) bei entsprechenden Fachhochschulstudien- gängen
– Hochschule Bremen – University of applied Sciences, Fakultät Architektur, Bau und Umwelt – School of Architecture Bremen
– Fachhochschule Münster (University of Applied Sciences) – Muenster School of Architecture
– Georg-Simon-Ohm- Hochschule Nürnberg Fakultät Architektur
– Hochschule Anhalt (University of Applied Sciences) Fachbereich Architektur, Facility Management und Geoinformation
– Hochschule Regensburg (University of Applied Sciences), Fakultät für Architektur
– Technische Universität München, Fakultät für Architektur
– Hochschule Lausitz, Studiengang Architektur, Fakultät für Bauen „seit Juli 2013: Brandenburgische Technische Universität
Cottbus-Senftenberg“
– Fachhochschule Lübeck, University of Applied Sciences, Fachbereich Bauwesen
– Fachhochschule für Technik und Wirtschaft Dresden, Fakultät Bauingenieurwesen / Architektur
– Fachhochschule Erfurt / University of Applied Sciences
– Hochschule Augsburg / Augsburg University of Applied Sciences
– Hochschule Koblenz, Fachbereich Bauwesen
– Hochschule München / Fakultät für Architektur
– Hochschule für Technik Stuttgart, Fakultät Architektur und Gestaltung
– SRH Hochschule Heidelberg
– Staatliche Akademie der Bildenden Künste Stuttgart, Fachbereich Architektur
– Hochschule Konstanz Technik, Wirtschaft und Gestaltung (HTWG)
– Jade Hochschule Fach bereich Archtektur
– Fachhochschule Potsdam, Fachbereich Architektur und Städtebau
– Hochschule Darmstadt
– HAWK Hochschule für angewandte Wissenschaft und Kunst Hildesheim / Holzminden / Göttingen -Fakultät Bauen und Erhalten, Studiengang Architektur
– Fachhochschule für Technik und Wirtschaft des Saarlandes
– Alanus Hochschule für Kunst und Gesellschaft
– Hochschule Karlsruhe Technik und Wirtschaft
Hochschule Trier Fachbereich Gestaltung – Fachrichtung Architektur
Technische Hochschule Mittelhessen (University of Applied Sciences) Fachbe reich Bauwesen
– Hochschule Anhalt (University of Applied Sciences) Fachbereich Architektur, Facility Management und Geoinformation
– Technische Universität München, Fakultät für Architektur
– Alanus Hochschule für Kunst und Gesellschaft, Bonn
– Hochschule Konstanz Technik, Wirtschaft und Gestaltung (HTWG)
Hochschule Bochum, Fachbereich Architektur
– Universität Stuttgart, Fakultät 1: Architektur und Stadtplanung
– Hochschule Mainz
Technische Universität Braunschweig, Fakultät Architektur, Bauingenieurwesen und Umweltwissenschaften
– Leibniz Universität Hannover, Fakultät für Architektur und Landschaft
– Fachhochschule Aachen, Fachbereich Architektur
– Universität Stuttgart, Architektur und Stadtplanung
– Hochschule Biberach, Fakultät Architektur und Energie-Ingenieurwesen, Studiengang Architektur
– KIT-Fakultät für Architektur, Karlsruher Institut für Technologie
RWTH Aachen (Rheinisch-Westfälische Technische Hochschule Aachen), Fakultät für Architektur
– Bauhaus-Universität Weimar
– Bauhaus-Universität Weimar, Fakultät Architektur
– Bauhaus-Universität Weimar, Fakultät Architektur und Urbanistik
– Brandenburgische Technische Universität Cottbus-Senftenberg, Fakultät 6: Architektur, Bauingenieurwesen und Stadtplanung
Bescheinigung einer zuständigen Architektenkammer über die Erfüllung der Qualifi kationsvoraussetzungen im Hinblick auf eine Eintragung in die Architektenliste
1988–1989 m.
2003–2004 m.
2000–2001 m.
2005–2006 m.
2010–2011 m.
2007–2008 m.
2009–2010 m.
2009–2010 m.
2004–2005 m.
2005–2006 m.
2006–2007 m.
2005–2006 m.
2004–2005 m.
2005–2006 m.
2005–2006 m.
2013–2014 m.
2006–2007 m.
2014–2015 m.
2016–2017 m.
2016–2017 m.
2012 m.
2003 m.
2008 m.
2016 m.
2016–2017 m.
2007–2008 m.
2010–2011 m.
2010–2011 m.
2009–2010 m.
2007–2008 m.
2014–2015 m.
2003–2004 m.
2009–2010 m.
2018–2019 m.
2007–2008 m.
2011–2012 m.
2018–2019 m.
2013–2014 m.
2003–2004 m.
2016–2017 m.
2019–2020 m.
2005–2006 m
2008–2009 m.
2013–2014 m.
2020–2021 m.
6.
Estija /
Eesti
Arhitektuurimagister
Eesti Kunstiakadeemia
2006–2007 m.
7.
Graikija /
Eλλάς
Δίπλωμα Αρχιτέκτονα - Μηχανικού
– Εθνικό Μετσόβιο Πολυτεχνείο (ΕΜΠ), τµήµα αρχιτεκτόνων – µηχανικών
– Αριστοτέλειο Πανεπιστήµο Θεσσαλονίκης (ΑΠΘ), τµήµα αρχιτεκτόνων – µηχανικών της
Πολυτεχνικής σχολής
– Πανεπιστήμιο Πατρών, τμήμα αρχιτεκτόνων - μηχανικών της Πολυ τεχνικής σχολής
– Πανεπιστήμιο Θεσσαλίας, Πολυτεχνική Σχολή, Τμήμα Αρχιτεκτόνων Μηχανικών
– Δημοκρίτειο Πανεπισ τήμιο Θράκης, Πολυ τεχνική Σχολή, Τμήμα Αρχιτεκτόνων Μηχανικών
– Πολυτεχνείο Κρήτης, Σχολή Αρχιτεκτόνων Μηχανικών
Βεβαίωση που χορηγεί το Τεχνικό Επιµελητήριο Ελλάδας (ΤΕΕ) και η οποία επιτρέπει την άσκηση δραστηριοτήτων στον τομέα της αρχιτεκτονικής
1988–1989 m.
2003–2004 m.
1999–2000 m.
1999–2000 m.
2004–2005 m.
8.
Ispanija /
España
Título oficial de arquitecto
Título de Graduado/a en Arquitectura
Graduado en fundamentos de la arquitectura + Máster en Arquitectura
Graduado en Estudios de Arquitectura + Máster Universitario en Arquitectura
Graduado o Graduada en Estudios deArquitectura + Máster Universitario en Arquitectura
Grado en Arquitectura
Rectores de las universidades enume- radas a continuación:
– Universidad politécnica de Cataluña, sscuelas écnicas superiores de rquitectura de Barcelona o del Vallès
– Universidad politécnica de Madrid, escuela técnica Superior de arquitectura de Madrid
– Escuela de Arquitectura de la Universidad de Las Palmas de Gran Canaria
– Universidad politécnica de Valencia, escuela técnica superior de arquitectura de Valencia
– Universidad de Sevilla, escuela técnica superior de Arquitectura de Sevilla
– Universidad de Valladolid, escuela técnica superior de arquitectura de Valladolid
– Universidad de Santiago de Compostela, escuela técnica superior de arquitectura de La Coruña
– Universidad de País Vasco, escuela técnica superior de arquitectura de San Sebastián
– Universidad de Navarra, escuela técnica superior de arquitectura de Pamplona
– Universidad de A Coruña,
– Universidad de Granada, Escuela Técnica Superior de Arquitectura de Granada
– Universidad de Alicante, escuela politécnica superior de Alicante
– Universidad Europea de Madrid
– Universidad Ramón Llull, escuela técnica superior de arquitectura de La Salle
– Universidad politécnica de Cataluña, escuela técnica superior de arquitectura de Barcelona
– Universidad Alfonso X El Sabio, centro politécnico superior de Villa nueva de la Cañada
– Universidad de Alcalá (Escuela de Arquitectura)
– Universidad Internacional de Cataluña, Escuela Técnica Superior de Arquitectura
– Universidad S.E.K. de Segovia, centro de estudios integrados de arquitectura de Segovia;
– Universidad Camilo José Cela de Madrid
– Universidad San Pablo CEU
– Universidad CEU Cardenal Herrera, Valencia-Escuela Superior de Enseñanzas Técnicas
– Universidad Rovira i Virgili
– Universidad de Málaga. Escuela Técnica Superior de Arquitectura
– Universidad de Girona. Escuela Politécnica Superior
– Universidad Pontificia de Salamanca
– Universidad Francisco de Vitoria
– IE Universidad. Escuela Técnica Superior de Estudios Integrados de Arquitectura
– IE Universidad, Escuela Técnica Superior de Estudios Integrados de Arquitectura
– Universidad de Zaragoza. Escuela de Ingeniería y Arquitectura
– Universidad Católica San Antonio de Murcia
– Universidad Politécnica de Cartagena
– Universidad Europea de Madrid
– Universitat Internacional de Catalunya
– Universidad San Jorge (Zaragoza)
– Universidad de Navarra
– Universidad de Girona. Escuela Politécnica Superior
– Universitat Ramon Llull, la Salle
– Universidad Alfonso X el Sabio
– Universidad San Pablo CEU - Madrid
– Universitat Politècnica de València
– Universidad de A Coruña. Escuela Técnica Superior de Arquitectura de A Coruña
– Universidad Rovira i Virgili
– Universidad Cardenal Herrera CEU
– Universidad Francisco de Vitoria
– Universidad de Málaga. Escuela Técnica Supe rior de Arquitectura
– Universidad de Las Palmas de Gran Canaria. Escuela de Arquitectura
– Universidad de Castilla La Mancha. Escuela de Arquitectura
– Universidad Camilo José Cela de Madrid
– Universidad de Alicante, escuela politécnica supe rior de Alicante
– Universidad de Sevilla, escuela técnica superior de arquitectura de Sevilla
– Universitat Politècnica de Catalunya
– Universidad de Valladolid - Escuela Técnica Superior de Arquitectura
– Universidad de Alcalá (Escuela de Arquitectura)
– Universidad Politécnica de Madrid. Escuela Técnica Superior de Arquitectura de Madrid
– Universidad Antonio de Nebrija
– Escuela Técnica Superior de Arquitectura - Universidad del Pais Vasco / Euskal Herriko Unibertsitatea
– Universidad Europea de Madrid
– Universidad Politécnica de Valencia. Escuela Técnica Superior de Arquitectura
– Universidad de Alicante, escuela politécnica supe rior de Alicante
– Universidad de Alcalá de Henares. Escuela Poli técnica de Alcalá de Henares
– Universidad Cardenal Herrera CEU
– Universidad Europea de Valencia
– Universidad Europea de Canarias
– Universidad de Sevilla, Escuela Técnica Superior de Arquitectura
– Universidad Rey Juan Carlos
– Universidad de Valladolid – Escuela Técnica Superior de Arquitectura
– Universidad de Zaragoza, Escuela de Ingeniería y Arquitectura
– Universidad de A Coruña. Escuela Técnica Superior de Arquitectura de A Coruña
– Universidad Politécnica de Catalunya
– Universidad de Navarra
– Universidad de Granada
– Universidad Pontificia de Salamanca
1988–1989 m.
1991–1992 m.
1994–1995 m.
1997–1998 m.
1998–1999 m.
1999–2000 m.
2000–2001 m.
2001–2002 m.
2002–2003 m.
2005–2006 m.
2006–2007 m.
2009–2010 m.
2008–2009 m.
2009–2010 m.
2010–2011 m.
2010–2011 m.
2015–2016 m.
2010–2011 m.
2011–2012 m.
2014–2015 m.
2015–2016 m.
2016–2017 m.
2013–2014 m.
2012–2013 m.
2013–2014 m.
2011–2012 m.
2015–2016 m.
2011–2012 m.
2015–2016 m.
2014–2015 m.
2017–2018 m.
2010–2011 m.
2010–2011 m.
9.
Prancūzija /
France
1. Diplôme d'architecte DPLG, y compris dans le cadre de la formation professionnelle continue et de la promotion sociale.
2. Diplôme d'architecte ESA
3. Diplôme d'architecte ENSAIS
4. Diplôme d’Etat d’architecte (DEA)
Diplôme d’Etat
d’architecte (DEA), dans le cadre de la formation professionnelle continue
5. Diplôme d’études de l’école spéciale d’architecture Grade 2 équivalent au diplôme d’Etat d’architecte
6. Diplôme d’architecte INSA de Strasbourg équivalent au diplôme d’Etat d’architecte conférant le grade de master (parcours architecte)
Diplôme d’architecte INSA de Strasbourg équivalent au diplôme d’Etat d’architecte conférant le grade de master (parcoursd’architecte pour ingénieur)
1. Le ministre chargé de l'architecture
2. École spéciale d'architecture de Paris
3. École nationale supérieure des arts et industries de Strasbourg, section architecture
4. Ecole Nationale Supérieured’Architecture et de Paysage de Bordeaux (Ministère chargé de l’architecture et Ministère chargé de l’enseignement supérieur)
Ecole Nationale Supérieure d’Architecture de Bretagne (Ministère chargé de l’architecture et Ministère chargé de l’enseignement supérieur
Ecole nationale supérieure d’architecture de Clermont-Ferrand (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Grenoble (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture et de paysage de Lille (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Lyon (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Marne La Vallée (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Marseille (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Montpellier (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Nancy (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Nantes (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Normandie (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Paris-Belleville (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Paris-La Villette (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Paris Malaquais (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Paris Val-de-Seine (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Saint-Etienne (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Strasbourg (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Toulouse (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Versailles (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Lyon (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Marseille (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Montpellier (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Nantes (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Ecole nationale supérieure d’architecture de Strasbourg (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
5. Ecole spéciale d’architecture (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
6. Institutnational des sciences appliquées de Strasbourg (INSA) (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Institut national des sciences appliquées de Strasbourg (INSA) (Ministère chargé de l’architecture et ministère chargé de l’enseignement supérieur)
Habilitation de l’architecte diplômé d’Etat à l’exercice de la maîtrise d’œuvre en son nom propre (HMONP) (Ministère chargé de l’architecture)
Diplôme d’architecte de l’ESA habilitant à exercer la maitrise d’œuvre en son nom propre, équivalent à l’habilitation de l’architecte diplômé d’Etat à l’exercice de la ma […]
Habilitation de l’architecte de l’INSA à exercer la maîtrise d’œuvre en son nom propre équivalent à l’HMONP, reconnue par le ministère chargé de l’architecture
Habilitation de l’architecte de l’INSA à exercer la maîtrise d’œuvre en son nom propre équivalent à l’HMONP, délivrée par le ministère chargé de l’architecture
1988–1989 m.
2005–2006 m.
2005–2006 m.
2004–2005 m.
2004–2005 m.
2004–2005 m.
2004–2005 m.
2004–2005 m.
2005–2006 m.
2004–2005 m.
2004–2005 m.
2005–2006 m.
2004–2005 m.
2005–2006 m.
2006–2007 m.
2005–2006 m.
2004–2005 m.
2004–2005 m.
2005–2006 m.
2004–2005 m.
2004–2005 m.
2006–2007 m.
2006–2007 m.
2006–2007 m.
2006–2007 m.
2006–2007 m.
2006–2007 m.
2005–2006 m.
2005–2006 m.
10.
Kroatija /
Hrvatska
Magistar / Magistrica inženjer / inženjerka arhitekture i urbanizma
Magistar / magistra inženjer / inženjerka arhitekture i urbanizma
Sveučilište u Zagrebu, Arhitektonski fakultet
Sveučilište u Splitu – Fakultet građevinarstva, arhitekture i geodezije
Diploma; Dopunska isprava o studiju; Potvrda HKA da podnositelj zahtjeva ispunjava kvalifikacijske uvje
Potvrda Hrvatske komore arhitekata da podnositelj zahtjeva zadovoljava uvijete za upis u komoru.
2005–2006 m.
2016–2017 m.
11.
Airija /
Ireland
1. Degree of Bachelor of Architecture (B.Arch. NUI)
2. Degree of Bachelor of Architecture (B.Arch.) (Previously, until 2002 – Degree standard diploma in architecture (Dip. Arch.)
3. Certificate of associate-ship (ARIAI)
4. Certificate of Membership (MRIAI)
5. Degree of Bachelor of Architecture (Honours) (B.Arch. (Hons) UL)
6. Degree of Bachelor of Architecture (Honours) (B.Arch. (Hons) WIT)
7. Master of Architecture (M.Arch)
8. Master of Architecture (March)
9. Master of Architecture
1. National University of Ireland to architecture graduates of University College Dublin
2. Technological University Dublin (Previously, until 2019 – Dublin Institute of Technology, Bolton Street, Dublin (College of Technology, Bolton Street, Dublin))
3. Royal Institute of Architects of Ireland
4. Royal Institute of Architects of Ireland
5. University of Limerick
6. South East Technological University (17 pastaba)
7. University College Cork and the Cork Institute of Technology through the Cork Centre for Architectural Education
8. University College Dublin
9. Technological University Dublin (TU Dublin)
Certificate of fulfilment of qualifications requirements for professional recognition as an architect in Ireland issued by the Royal Institute of Architects of Ireland (R […]
1988–1989 m.
2005–2006 m.
2005–2006 m.
2006–2007 m.
2007–2008 m.
2019–2020 m.
12.
Italija / Italia (1 pastaba)
Laurea in architettura
Laurea in ingegneria edile – architettura
– Università di Camerino
– Università di Catania – Sede di Siracusa
– Università di Chieti
– Università di Ferrara
– Università di Firenze
– Università di Genova
– Università di Napoli Federico II
– Università di Napoli II
– Università di Palermo
– Università di Parma
– Università di Reggio Calabria
– Università di Roma „La Sapienza“
– Università di Roma III
– Università di Trieste
– Politecnico di Bari
– Politecnico di Milano
– Politecnico di Torino
– Istituto universitario di architettura di Venezia
– Università degli Studi
„Mediterranea“ di Reggio Calabria
– Università dell'Aquilla
– Università di Pavia
– Università di Roma „La Sapienza“
Diploma di abilitazione all'esercizo indipendente della professione che viene rilasciato dal ministero della Pubblica istruzione (ora Ministero dell’ist ruzione, dell’uni […]
1988–1989 m.
2000–2001 m.
1998–1999 m.
Laurea specialistica in ingegneria edile – architettura
Laurea magistrale in ingegneria edile – architettura
Laurea specialistica quinquennale in Architettura
Laurea magistrale quinquennale in Architettura
Laurea specialistica in architettura (Progettazione architettonica)
Laurea magistrale in archi tettura (Progettazione architettonica)
Laurea specialistica in Architettura
Laurea Specialistica in Architettura (Progettazione Urbanistica)
Laurea Specialistica in Progettazione dell’Architettura
Laurea magistrale in Architettura
Laurea specialistica in architettura -progettazione architettonica e urbana (13 pastaba)
Laurea Magistrale in archi tettura -progettazione archi tettonica e urbana (13 pastaba)
Laurea Magistrale Architettura - Rigenerazione Urbana
Laurea Specialistica in Architettura (Progettazione Urbana)
Laurea Magistrale in Architettura (Progettazione Urbana)
Laurea Specialistica in Architettura (Progettazione urbana e territoriale)
Laurea Specialistica in architettura (Architettura delle costruzioni)
Laurea magistrale in architettura (Architettura delle costruzioni)
Laurea Specialistica Archi tettura delle Costruzioni
Laurea Specialistica in Architettura (Restauro)
Laurea Magistrale in Archi tettura (Restauro)
Laurea Specialista in Archi tettura (costruzione)
Laurea Specialistica in Architettura (Restauro e Valorizzazione)
Laurea Specialistica in Architettura (Ambiente e Paesaggio)
Laurea Specialistica in Architettura (Nuove Qualità delle Costruzioni e dei Contesti)
Laurea Magistrale in Architettura e Ingegneria Edile
Laurea Magistrale in Archi tettura e Progetto dell’Ambiente Urbano
Laurea Magistrale in Architettura - Progettazione degli Interni e per l’Autonomia
Laurea Magistrale in Architettura - Rigenerazione dell'Ambiente Costruito (Architecture - Regeneration of Built Environment - ARBE)
Laurea Specialistica Progettazione delle Scenografie, degli allestimenti e delle Architetture di Interno (3 pastaba)
Laurea Specialistica Architettura e Restauro (4 pastaba)
Laurea Specialistica Architettura e Progettazione Urbana (5 pastaba)
Laurea Specialistica Architettura, Progettazione Strut turale e Riabilitazione (6 pastaba)
Laurea Specialistica Architettura, Progettazione Strut turale e Riabilitazione (7 pastaba)
Laurea Specialistica Restauro dell’Architettura (8 pastaba)
Laurea Specialistica Architettura - Restauro dell’Architettura (9 pastaba)
Laurea Magistrale in Architettura - Progettazione architettonica
Laurea Magistrale in Architettura e Città Sostenibili
Laurea Magistrale in Architettura e Città, Valutazione e progetto
Laurea Specialistica in Architettura e Città, Valutazione e progetto
Laurea Magistrale in Architettura - Arredamento e Progetto
Laurea Magistrale in Architettura Manutenzione e Gestione
Laurea Magistrale Architettura - Interni e
Allestimenti (10 pastaba)
Laurea Magistrale Architettura - Restauro dell’Architettura (11 pastaba)
Laurea Magistrale Architettura – Costruzione (12 pastaba)
Laurea Magistrale in Architettura Costruzione Città
Laurea Magistrale in Architettura per il Progetto Sostenibile
Laurea Magistrale in Architettura per il Restauro e la Valorizzazione del Patrimonio
Laurea Magistrale Architet tura per la Sostenibilità
Laurea Magistrale Architettura per l’Ambiente Costruito
Laurea Magistrale in Architettura e Culture del Progetto
Laurea Magistrale in Architettura e Innovazione
Laurea Magistrale in Architettura per il Nuovo e l’Antico
Laurea Magistrale in Architettura - Restauro
Laurea Magistrale Sustainable Architecture and Landscape Design – Architettura Sostenibile e Progetto del Paesaggio
Laurea Magistrale Architectural Design and History – Progettazione Architettonica e Storia
Laurea Magistrale Architet tura e Disegno Urbano
Laurea Magistrale Architettura-Ambiente Costruito-Interni
Laurea Magistrale Architecture and Creative Practices for the City and Landscape
– Università dell'Aquilla
– Università di Pavia
– Università di Roma „La Sapienza“
– Università di Ancona
– Università di Basilicata –
Potenza
– Università di Pisa
– Università di Bologna
– Università di Catania
– Università di Genova
– Università di Palermo
– Università di Napoli Federico II
– Università di Roma Tor Vergata
– Università di Trento
– Politecnico di Bari
– Politecnico di Milano
– Università degli studi di Brescia
– Università degli Studi di Cagliari
– Università Politecnica delle Marche
– Università degli studi della Calabria
– Università degli studi di Salerno
– Università dell’Aquila
– Università di Pavia
– Università di Roma „La Sapienza“
– Università di Pisa
– Università di Bologna
– Università di Catania
– Università di Genova
– Università di Palermo
– Università di Napoli Federico II
– Università di Roma – Tor Vergata
– Università di Trento
– Politecnico di Bari
– Politecnico di Milano
– Università degli studi di Salerno
– Università degli studi della Calabria
– Università degli studi di Brescia
– Università Politecnica delle Marche
– Università degli Studi di Perugia
– Università degli Studi di Padova
– Università degli Studi di Genova
– Prima Facoltà di Architettura dell'Università di Roma „La Sapienza“
– Università di Ferrara
– Università di Genova
– Università di Palermo
– Politecnico di Milano
– Politecnico di Bari
– Università di Firenze
– Prima Facoltà di Archi tettura dell’Università di Roma „La Sapienza“
– Università di Ferrara
– Università di Genova
– Università di Palermo
– Politecnico di Milano
– Politecnico di Bari
– Università di Firenze
– Università di Roma Tre
– Università degli Studi di Napoli „Federico II“
Università di Roma Tre
– Università di Napoli II
– Politecnico di Milano II
– Facoltà di architettura dell’Università degli Studi G. D’Annunzio di Chieti-Pescara
– Facoltà di architettura, Pianificazione e Ambiente del Politecnico di Milano
– Facoltà di Architettura dell’Università degli studi di Trieste
– Facoltà di Architettura di Siracusa, Università di Catania
– Facoltà di architettura, Università degli Studi di Parma
– Facoltà di Architettura, Università di Bologna
– Università IUAV di Venezia
– Politecnico di Torino
– Facoltà di Architettura Valle Giulia, Università degli Studi di Roma „La Sapienza“
– Università degli Studi di Camerino
– Università di Napoli Federico II
– Università degli Studi
„Mediterranea“ di Reggio Calabria
– Università degli Studi di Sassari
– Università degli Studi
„Mediterranea“ di Reggio Calabria
– Università di Firenze
– Politecnico di Milano II
– Università di Napoli II
– Università di Napoli Federico II
– Facoltà di architettura dell’Università degli Studi G. D’Annunzio di Chieti-Pescara
– Facoltà di architettura, Pianificazione e Ambiente del Politecnico di Milano
– Università IUAV di Venezia
– Facoltà di Architettura, Università di Bologna
– Facoltà di Architettura di Siracusa, Università di Catania
– Facoltà di architettura, Università degli Studi di Parma
– Facoltà di architettura dell’Università degli Studi di Trieste
– Università degli Studi di Trieste
– Università degli Studi di Camerino
– Università degli Studi di Enna „Kore“
– Università degli Studi di Firenze
– Università degli Studi di Cagliari
– Università degli Studi di Udine
– Università degli Studi
„Mediterranea“ di Reggio Calabria
– Università degli Studi di Sassari
– Università degli Studi della Basilicata
– Università degli Studi di Genova
– Università di Bologna
Facoltà „Ludovico Quaroni“ dell’Università degli Studi „La Sapienza“ di Roma
Facoltà „Ludovico Quaroni“ dell’Università degli Studi „La Sapienza“ di Roma
Università degli Studi di Roma „La Sapienza“
Università di Roma Tre
Università di Roma Tre
Politecnico di Torino
Politecnico di Milano (Facoltà di Architettura civile)
Politecnico di Milano (Facoltà di Architettura civile)
Università degli Studi di Cagliari
– Facoltà di architettura di Valle Giulia dell’Uni versità degli Studi „La Sapienza“ di Roma
– Università degli Studi di Roma Tre - Facoltà di Architettura
– Università degli Studi di Napoli „Federico II“
– Facoltà di architettura di Valle Giulia dell’Uni versità degli Studi „La Sapienza“ di Roma
– Università degli Studi di Roma Tre - Facoltà di Architettura
– Università degli Studi di Napoli „Federico II“
Politecnico di Torino
Politecnico di Torino
Politecnico di Torino
Università degli Studi della Campania „Luigi Vanvitelli“ (Seconda Università degli Studi di Napoli) (2 pastaba)
Università degli Studi della Campania „Luigi Vanvitelli“ (Seconda Università degli Studi di Napoli) (2 pastaba)
Università degli Studi della Campania „Luigi Vanvitelli“ (Seconda Università degli Studi di Napoli) (2 pastaba)
Università degli Studi della Campania „Luigi Vanvitelli“ (Seconda Università degli Studi di Napoli) (2 pastaba)
Università degli Studi della Campania „Luigi Vanvitelli“
Università degli Studi di Roma „La Sapienza“
Università degli Studi di Napoli „Federico II“
– Politecnico di Torino
Università degli Studi di Parma
Università degli Studi di Napoli „Federico II“
Università degli Studi di Napoli „Federico II“
Università degli Studi di Napoli „Federico II“
Università degli Studi di Napoli „Federico II“
Università degli Studi di Roma „La Sapienza“
Politecnico di Torino
Politecnico di Torino
Politecnico di Torino
Politecnico di Torino
Politecnico di Torino
Università IUAV di Venezia
Università IUAV di Venezia
Università IUAV di Venezia
Università degli Studi
„Mediterranea“ di Reggio Calabria
Politecnico di Milano
Università di Bologna
2000–2001 m.
2001–2002 m.
2002–2003 m.
2003–2004 m.
2005–2006 m.
2004–2005 m.
2010–2011 m.
2004–2005 m.
2004–2005 m.
2004–2005 m.
2006–2007 m.
2008–2009 m.
2014–2015 m.
1998–1999 m.
1999–2000 m.
2001–2002 m.
2004–2005 m.
2001–2002 m.
2005–2006 m.
2004–2005 m.
2001–2002 m.
2002–2003 m.
2004–2005 m.
2005–2006 m.
2005–2006 m.
2001–2002 m.
2004–2005 m.
2014–2015 m.
2006–2007 m.
2004–2005 m.
2008–2009 m.
2009–2010 m.
2010–2011 m.
2014–2015 m.
2021–2022 m.
2000–2001 m.
2004–2005 m.
2018–2019 m.
2001–2002 m.
2004–2005 m.
2002–2003 m.
2001–2002 m.
2004–2005 m.
2005–2006 m.
2004–2005 m.
2001–2002 m.
2005–2006 m.
2004–2005 m.
2009–2010 m.
2004–2005 m.
2002–2003 m.
2005–2006 m.
2005–2006 m.
2007–2008 m.
2009–2010 m.
2009–2010 m.
2011–2012 m.
2023–2024 m.
2002–2003 m.
2005–2006 m.
2005–2006 m.
2004–2005 m.
2013–2014 m.
2019–2020 m.
2004–2005 m.
2007–2008 m.
2008–2009 m.
2008–2009 m.
2009–2010 m.
2010–2011 m.
2010–2011 m.
2010–2011 m.
2010–2011 m.
2010–2011 m.
2013–2014 m.
2013–2014 m.
2013–2014 m.
2013–2014 m.
2015–2016 m.
2015–2016 m.
2017–2018 m.
2017–2018 m.
2021–2022 m.
13.
Kipras /
Κύπρος
Δίπλωμα Αρχιτέκτονα - Μηχανικού στην αρχιτεκτονική
Professional Diploma in Architecture
Δίπλωμα Αρχιτεκτονικής (5 έτη)
Δίπλωμα Αρχιτέκτονα Μηχανικού (5 ετούς φοίτησης)
Δίπλωμα Αρχιτέκτονα Μηχανικού (5 ετούς φοίτησης)
– Πανεπιστήμιο Κύπρου
– University of Nicosia
– Frederick University, Σχολή Αρχιτεκτονικής, Καλών και Εφαρμοσμένων Τεχνών του Πανεπιστημίου Frederick
– Frederick University, Σχολή Αρχιτεκτονικής, Καλών και Εφαρμοσμένων Τεχνών του Πανεπιστημίου Frederick
Frederick University, Πολυτεχνική Σχολή, Τμήμα Αρχιτεκτόνων Μηχανικών του Πανεπιστημίου Frederick
Βεβαίωση που εκδίδεται από το Επιστημονικό και Τεχνικό Επιμελητήριο Κύπρου (ΕΤΕΚ) η οποία επιτρέπει την άσκηση δραστηριοτήτων στον τομέα της αρχιτεκτονικής
2005–2006 m.
2006–2007 m.
2008–2009 m.
2008–2009 m.
2014–2015 m.
14.
Latvija
Arhitekta diploms
Profesionālais maģistra
grāds arhitektūrā Arhitekta profesionālā kvalifikācija
Rīgas Tehniskā universitāte
Biznesa, mākslas un tehnoloģiju augstskola „RISEBA“
Latvijas Arhitektu savienības sertificēšanas centra Arhitekta prakses sertifikāts
2007–2008 m.
2016–2017 m.
15.
Lietuva
Bakalauro diplomas (architektūros bakalauras)
Magistro diplomas (architektūros magistras)
Magistro diplomas (architektūros magistras)
– Kauno technologijos universitetas
– Vilniaus Gedimino technikos universitetas
– Vilniaus dailės akademija
– Kauno technologijos universitetas
– Vilniaus Gedimino technikos universitetas
– Vilniaus dailės akademija
– Kauno technologijos universitetas
– Vilniaus Gedimino technikos universitetas
– Vilniaus dailės akademija
Architekto kvalifikacijos atestatas (atestuotas architektas)
2007–2008 m.
2016–2017 m.
16.
Liuksembur-
gas /
Luxembourg
Master en Architecture
Université du Luxembourg
2017–2018 m.
17.
Vengrija /
Magyarország
Okleveles épitészmérnök MS
Okleveles épitészmérnök
Okleveles építészmérnök
– Budapesti Müszaki és Gazdaságtudományi Egyetem – Épitészmérnöki Kar
– Széchenyi István Egyetem, Györ – Müszaki Tudományi Kar
– Pécsi Tudományegyetem – Pollack Mihály Műszaki Kar
A területi illetékes építészkamara hatósági bizonyítványa a szakmagyakorlási jogosultságról.
2007–2008 m.
2007–2008 m.
2007–2008 m.
18.
Malta
Degree in Bachelor of Engineering and Architecture (Hons)
Università ta’ Malta
Warrant b’titlu ta’ „Perit“ mahrug mill-Bord tal-Warrant
2007–2008 m.
19.
Nyderlandai /
Nederland
1. Het getuigschrift van het met goed gevolg afgelegde doctoraal examen van de studierichting bouwkunde, afstudeerrichting architectuur
Master of Science in Architecture, Urbanism & Building Sciences variant Architecture
1. Technische Universiteit te Delft
Technische Universiteit Delft, Faculteit Bouwkunde
Verklaring van de Stichting Bureau Architectenregister die bevestigt dat de opleiding voldoet aan de normen van artikel 46.
Nuo 2014/2015: Verklaring van Bureau Architectenregister die bevestigt dat aan de eisen voor de beroepskwalificatie van architect is voldaan
1988–1989 m.
2002–2003 m.
2. Het getuigschrift van het met goed gevolg afgelegde doctoraal examen van de studierichting bouwkunde, differentiatie architectuur en urbanistiek
Master of Science in Architecture, Building and Planning (specialisatie: Architecture)
2. Technische Universiteit te Eindhoven
Technische Universiteit Eindhoven
2002–2003 m.
3. Het getuigschrift hoger beroepsonderwijs, op grond van het met goed gevolg afgelegde examen verbonden aan de opleiding van de tweede fase voor beroepen op het terrein  […]
Master of Architecture
Master of Science
– de Amsterdamse Hogeschool voor de Kunsten te Amsterdam
– de Hogeschool Rotterdam en omstreken te Rotterdam
– de Hogeschool Katholieke
Leergangen te Tilburg
– de Hogeschool voor de Kunsten te Arnhem
– de Rijkshogeschool Groningen te Groninge
– de Hogeschool Maastricht te Maastricht
ArtEZ hogeschool voor de kunsten / ArtEZ Academie van Bouwkunst
Amsterdamse Hogeschool voor de Kunsten / Academie van Bouwkunst Amsterdam
Hanze Hogeschool Groningen / Academie van Bouwkunst Groningen
Hogeschool Rotterdam / Rotterdamse Academie van Bouwkunst
Fontys Hogeschool voor de Kunsten / Academie voor Architectuur en Stedenbouw in Tilburg
ArtEZ hogeschool voor de kunsten / ArtEZ Academie van Bouwkunst
Amsterdamse Hogeschool voor de Kunsten / Academie van Bouwkunst Amsterdam
Hanze Hogeschool Groningen / Academie van Bouwkunst Groningen
Hogeschool Rotterdam / Rotterdamse Academie van Bouwkunst
Fontys Hogeschool voor de Kunsten / Academie voor Architectuur en Stedenbouw in Tilburg
1988–1989 m.
2003–2004 m.
2015–2016 m.
20.
Austrija /
Österreich
1. Diplom-Ingenieur, Dipl.-Ing.
2. Diplom-Ingenieur, Dipl.-Ing.
3. Diplom-Ingenieur, Dipl.-Ing.
4. Magister der Architektur, Magister architecturae, Mag. Arch.
5. Magister der Architektur, Magister architecturae, Mag. Arch.
6. Magister der Architektur, Magister architecturae, Mag. Arch.
7. Bachelor of Science in Engineering (BSc) (aufgrund eines Bachelorstudiums), Diplom-Ingenieur/in (Dipl.-Ing. oder DI) für technisch-wissenschaftlich Berufe (aufgrund ei […]
8. Diplom-Ingenieur, Dipl.-Ing
9. Diplom-Ingenieur, Dipl.-Ing.
10. Diplom-Ingenieur, Dipl.-Ing.
11. Master of Architecture (MArch) (aufgrund eines Bachelor- und eines Masterstudiums entspricht MSc)
12. Masterstudium der Architektur
13. BA-Studiengang Bauplanung u. Bauwirtschaft Studienzweig Architektur u. MA-Studiengang Architektur
14. Bachelorstudiengang „Green Building“ und Masterstudiengang „Architektur - Green Building“
1. Technische Universität Graz (Erzherzog-Johann-Universität Graz)
2. Technische Universität Wien
3. Universität Innsbruck (Leopold- Franzens-Universität Innsbruck)
4. Universität für Angewandte Kunst in Wien
5. Akademie der Bildenden Künste in Wien
6. Universität für künstlerishe und industrielle Gestaltung in Linz
7. Fachhochschule Kärnten
8. Universität Innsbruck (Leopold-Franzens-Universität Innsbruck)
9. Technische Universität Graz (Erzherzog-Johann- Universität Graz)
10. Technische Universität Wien
11. Universität für künstlerische und industrielle Gestaltung Linz
11. Akademie der bildenden Künste Wien
12. Universität für angewandte Kunst Wien
13. Fachhochschule Joanneum Graz
14. Fachhochschule Campus Wien
Bescheinigung des Bundesministers für Wissenschaft, Forschung und Wirtschaft über die Erfüllung der Voraussetzung für die Eintragung in die Architektenkammer / Bescheinig […]
1998–1999 m.
2004–2005 m.
2008–2009 m.
2008–2009 m.
2006–2007 m.
2008–2009 m.
2008–2009 m.
2011–2012 m.
2015–2016 m.
2016–2017 m.
21.
Lenkija /
Polska
Magister inżynier architekt (mgr inż. arch.)
Dyplom ukończenia studiów wyższych potwierdzający uzyskanie tytułu zawodowego magistra inżyniera architekta
Dyplom studiów wyższych potwierdzający uzyskanie tytułu zawodowego magistra inżyniera architekta
– Politechnika Białostocka
– Politechnika Gdańska
– Politechnika Łódzka
– Politechnika Śląska
– Zachodniopomorski Uniwersytet Technologiczny w Szczecinie
– Politechnika Warszawska
– Politechnika Krakowska
– Politechnika Wrocławska
– Krakowska Akademia im. Andrzeja Frycza Modrzewskiego
– Wyższa Szkoła Ekologii i Zarządzania w Warszawie
– Politechnika Lubelska
– Uniwersytet Techniczno-Przyrodniczy im. Jana i Jędrzeja Śniadeckich w Bydgoszczy
– Politechnika Poznańska
– Uniwersytet Zielonogórski
– Politechnika Rzeszowska
– Sopocka Szkoła Wyższa (16 pastaba)
– Sopocka Akademia Nauk Stosowanych
Politechnika Świętokrzyska
Zaświadczenie o członkostwie w okręgowej izbie architektów / Zaświadczenie Krajowej Rady Izby Architektów RP potwierdzające posiadanie kwalifikacji do wykonywania zawodu  […]
2007–2008 m.
2003–2004 m.
2011–2012 m.
2008–2009 m.
2011–2012 m.
2007–2008 m.
2008–2009 m.
2015–2016 m.
2021–2022 m.
2012–2013 m.
22.
Portugalija /
Portugal
Carta de curso de licenciatura em
Arquitectura
Carta de Curso de Licenciatura em Arquitectura e Urbanismo
Para os cursos iniciados a partir do ano académico de 1991–1992 m.
Mestrado integrado em Arquitectura
Carta de curso de Mestrado integrado em Arquitectura
Carta de curso de Mestrado Integrado em Arquitectura e Urbanismo
Diploma de Mestre em Arquitectura
Carta de Curso, Grau de Licenciado
Carta de curso de mestre em Arquitectura
Certidão de Licenciatura em Arquitectura
Diploma de Mestrado Integrado em Arquitectu
– Faculdade de arquitectura da Universidade técnica de Lisboa
– Faculdade de arquitectura da Universidade do Porto
– Escola Superior Artística do Porto
– Faculdade de Ciências e Tecnologia da Universidade de Coimbra
– Universidade Lusíada de Lisboa
– Faculdade de Arquitectura e Artes da Universidade Lusíada de Vila Nova de Famalicão
– Universidade Lusófona de Humanidades e Tecnologia
– Instituto Superior Manuel Teixeira Gomes
– Universidade do Minho
– Instituto Superior Técnico da Universidade Técnica de Lisboa
– ISCTE-Instituto Universitário de Lisboa
– Escola Superior Gallaecia
– UPT Universidade Portucalense Infante D. Henrique
– Faculdade de Arquitectura e Artes da Universidade Lusíada do Porto
– Universidade Autónoma de Lisboa
– Universidade Técnica de Lisboa (Instituto Superior Técnico)
– Escola Superior Artística do Porto
– Universidade Lusófona do Porto
– Universidade do Minho
– ISCTE-Instituto Universitário de Lisboa
– Universidade Lusíada de Vila Nova de Famalicão
– Universidade Lusófona de Humanidades e Tecnologias
– Faculdade de Arquitectura da Universidade Técnica de Lisboa
– Universidade de Évora
– Escola Superior Artística do Porto (ESAP)
– Instituto Superior Manuel Teixeira Gomes
– Universidade Lusíada do Porto
– Universidade Fernando Pessoa
– UPT - Universidade Portucalense Infante D. Henrique (20 pastaba)
– Universidade Lusíada de Lisboa
– Universidade da Beira Interior
– Universidade de Coimbra
– Universidade de Évora
– Universidade do Porto
Universidade Católica Portuguesa Centro Regional das Beiras
Universidade Católica Portuguesa Centro Regional das Beiras
Certificado de cumprimento dos pré-requisitos de qualificação para inscrição na Ordem dos Arquitectos, emitido pela competente Ordem dos Arquitectos
1988–1989 m.
1986–1987 m.
1993–1994 m.
1995–1996 m.
1997–1998 m.
1997–1998 m.
1998–1999 m.
1998–1999 m.
2002–2003 m.
2021–2022 m.
1991–1992 m.
2001–2002 m.
2001–2002 m.
2003–2004 m.
2005–2006 m.
1997–1998 m.
1999–2000 m.
2006–2007 m.
1995–1996 m.
2008–2009 m.
2007–2008 m.
1988–1989 m. (Licenciatura)
2007–2008 m.
(Mestrado)
2006–2007 m.
2006–2007 m.
2006–2007 m.
2002–2003 m.
1988–1989 m.
2003–2004 m.
2008–2009 m.
2001–2002 m.
2003–2004 m.
2001–2002 m.
2001–2002 m.
23.
Rumunija /
România
Diploma de arhitect
Diploma de licenţă (15 pastaba)
Diploma de licenţă și master
– Universitatea de arhitectură şi urbanism „ION MINCU“
– Universitatea „Politeh nică“ din Timişoara
– Universitatea Tehnică din Cluj–Napoca
– Universitatea Tehnică
„Gheorghe Asachi“ din Iaşi
– Universitatea Spiru Haret –Facultatea de Arhitectură
– Universitatea de arhitectură şi urbanism „ION MINCU“
– Universitatea „Politeh nică“ din Timişoara
– Universitatea Tehnică din Cluj–Napoca
– Universitatea Tehnică
„Gheorghe Asachi“ din Iaşi
– Universitatea Spiru Haret
– Facultatea de Arhitectură
– Universitatea de arhitectură şi urbanism „ION MINCU“
– Universitatea „Politehnică“ din Timişoara
– Universitatea Tehnică din Cluj–Napoca
– Universitatea Tehnică
„Gheorghe Asachi“ din Iaşi
– Universitatea Spiru Haret
– Facultatea de Arhitectură
Certificat de dobândire a dreptului de semnătură si de înscriere în Tabloul Naţional al Arhitecţilor
2010–2011 m.
2011–2012 m.
2010–2011 m.
2007–2008 m.
2009–2010 m.
2011–2012 m.
2011–2012 m.
2011–2012 m.
24.
Slovėnija /
Slovenija
Magister inženir arhitek ture / Magistrica inženirka arhitekture
Diploma o pridobljeni magistrski izobrazbi 2. Stopnje
Univerza v Ljubljani, Fakulteta za Arhitekturo
Univerza v Mariboru, Fakulteta za gradbeništvo, prometno inženirstvo in arhitekturo
Potrdilo Zbornice za arhitekturo in prostor o usposobljenosti za opravljanje nalog odgovornega projektanta arhitekture (galioja iki 2019 m. birželio 1 d.)
Potrdilo Zbornice za arhitekturo in prostor Slovenije o vpisu v imenik pooblaščenih arhitektov ali Potrdilo Zbornice za arhitekturo in prostor Slovenije o izpolnjevanju p […]
2007–2008 m.
25.
Slovakija / Slovensko
Diplom inžiniera Architekta (titul Ing. arch.)
Diplom magistra umení (titul Mgr. art.)
– Slovenská technická univerzita v Bratislave, Fakulta architektúry, študijný odbor 5.1.1 Architektúra a urbanizmus
– Technická univerzita v Košiciach, Fakulta umení, študijný odbor 5.1.1. Architektúra a urbanizmus
– Vysoká škola výtvarných umení v Bratislave, študijný odbor 2.2.7 ‘Architektonická tvorba’
Certifikát vydaný Slovenskou komorou architektov na základe
3-ročnej praxe pod dohľadom a vykonania autorizačnej skúšky
2007–2008 m.
2004–2005 m.
2007–2008 m.
26.
Suomija /
Suomi /
Finland
Arkkitehdin tutkinto / Arkitektexamen
– Teknillinen korkeakoulu / Tekniska högskolan (Helsinki)
– Tampereen teknillinen korkeakoulu /
Tammerfors tekniska högskola
– Oulun yliopisto / Uleåborgs universitet
– Aalto-yliopisto / Aaltouniversitetet
– Tampereen teknillinen yliopisto / Tammerfors tekniska universitet (iki 2017–2018 m.)
– Tampereen yliopisto / Tammerfors universitet (nuo 2018–2019 m.)
– Oulun yliopisto
– Tampereen teknillinen yliopisto
– Aalto-yliopisto / Aaltouniversitetet
1998–1999 m.
2010–2011 m.
2010–2011 m.
2010–2011 m.
27.
Švedija /
Sverige
Arkitektexamen
– Chalmers Tekniska Högskola AB
– Kungliga Tekniska Högskolan
– Lunds Universitet
– Umeå universitet
1998–1999 m.
2009–2010 m.
28.
Jungtinė
Karalystė /
United
Kingdom
1. Diplomas in architecture
(14 pastaba)
2. Degrees in architecture
(14 pastaba)
3. Final examination
(14 pastaba)
– Final Examination (ARB/RIBA Part 2)
(14 pastaba)
4. Examination in architecture (14 pastaba)
5. Examination Part II (14 pastaba)
6. Master of Architecture (14 pastaba)
7. Graduate Diploma in Architecture (14 pastaba)
8. Professional Diploma in Architecture
(14 pastaba)
9. Graduate Diploma in Architecture / MArch Architecture
(14 pastaba)
10. Postgraduate Diploma in Architecture
(14 pastaba)
11. MArch Architecture (ARB/RIBA Part 2) (14 pastaba)
12. Master of Architecture (MArch) (14 pastaba)
13. Postgraduate Diploma in Architecture and Architectural Conservation
(14 pastaba)
14. Postgraduate Diploma in Architecture and Urban Design (14 pastaba)
15. MPhil in Environmental Design in Architecture (Option B) (14 pastaba)
– MPhil in Architecture and Urban Design
(14 pastaba)
16. Professional Diploma in Architecture: Advanced Environmental and Energy Studies
(14 pastaba)
17. MArchD in Applied Design in Architecture
(14 pastaba)
18. M’Arch (14 pastaba)
19. Master of Architecture (International)
(14 pastaba)
20. Master of Architecture with Honours (14 pastaba)
21. MArch (Architecture) (14 pastaba)
22. The degree of Master of Architecture in the College of Humanities and Social Science
(14 pastaba)
23. MArch Architecture (14 pastaba)
24. MArch: Master of Architecture
(14 pastaba)
25. Master of Architecture with Urban Planning (14 pastaba)
26. MArch Architecture: Collaborative Practice
(14 pastaba)
27. Master of Architecture M.Arch (14 pastaba)
28. Professional diploma in Designing Architecture
(14 pastaba)
29. Master of Architecture in Architecture
(14 pastaba)
30. Master of Architecture, in Architecture
(14 pastaba)
31. Master of Architecture (MArch) in Architecture
(14 pastaba)
32. M.Arch in Architecture (14 pastaba)
33. MArch Architecture Part 2 (14 pastaba)
34. Master of Architecture (ARB/RIBA Part 2) (14 pastaba)
35. MArch Architecture with Collaborative Practice Research (ARB/RIBA Part 2) (14 pastaba)
36. MArch Sustainable Architecture
(14 pastaba)
1. – Universities
– Colleges of Art
– Schools of Art
– Cardiff University
– University for the Creative Arts
– Birmingham City University
– University of Nottingham
2. Universities
3. Architectural Association
– Architectural Association
4. Royal College of Art
5. Royal Institute of British Architects
6.– University of Liverpool
– Cardiff University
– University of Plymouth
– Queens University, Belfast
– Northumbria University
– University of Brighton
– University of Kent
– University of Ulster
– University of Edinburgh/Edinburgh School of Architecture and Landscape Architecture
– University of Newcastle upon Tyne
– University of Lincoln
– University of Huddersfield
– University of the West of England
– University of Westminster
– University for the Creative Arts
– University of Central Lancashire
– Coventry Universi
7. University College London
8. University of East London
– Northumbria University
9. University College London
10. – Leeds Metropolitan University
– University of Edinburgh
– Sheffield Hallam University
11. – University College London
– University of Nottingham
– University of East London
12. Birmingham City University)
– Arts University Bournemouth
– Leeds Metropolitan University
– Leeds Beckett University
(until 2014 Leeds Metropolitan University)
– University of Brighton
13. University of Edinburgh
14. University of Edinburgh
15. University of Cambridge
– University of Cambridge
16. University of East London/Centre for Alternative Technology
17. Oxford Brookes University
18. University of Portsmouth
19. University of Huddersfield
20. University of Liverpool
21. Kingston University
22. University of Edinburgh / Edinburgh School of Architecture and Landscape Architecture
23. University of the Arts London is the awarding body and the MArch Architecture is offered by Central Saint Martins
24. London South Bank University
25. University of Dundee
26. University of Sheffield
27. Hull School of Art and Design (Open University)
28. London Metropolitan University (qualification offered by the London School of Architecture)
29. De Montfort University
30. Liverpool John Moores University
31. Nottingham Trent University
32. Sheffield Hallam University
33. University of Greenwich
34. Arts University Bournemouth
35. University of Nottingham
36. The University of East London (qualification offered by the Centre for Alternative Technology)
Certificate of architectural education, issued by the Architects Registration Board.
The diploma and degree courses in architecture of the universities, schools and colleges of art should have met the requisite threshold standards as laid down in Article  […]
EU nationals who possess the Royal Institute of British Architects Part I and Part II certificates, which are recognised by ARB as the competent authority, are eligible.  […]
An Architects Registration Board Part 3 Certificate of Architectural Education
1988–1989 m.
2006–2007 m.
2008–2009 m.
2008–2009 m.
2008–2009 m.
1988–1989 m.
2011–2012 m.
2006–2007 m.
2006–2007 m.
2007–2008 m.
2009–2010 m.
2009–2010 m.
2010–2011 m.
2006–2007 m.
2008–2009 m.
2009–2010 m.
2011–2012 m.
2011–2012 m.
2012–2013 m.
2011–2012 m.
2011–2012 m.
2013–2014 m.
2014–2015 m.
2017–2018 m.
2006–2007 m.
2007–2008 m.
2008–2009 m.
2008–2009 m.
2007–2008 m.
2008–2009 m.
2009–2010 m.
2011–2012 m.
2013–2014 m.
2013–2014 m.
2010–2011 m.
2011–2012 m.
2011–2012 m.
2014–2015 m.
2015–2016 m.
2008–2009 m.
2008–2009 m.
2009–2010 m.
2013–2014 m.
2008–2009 m.
2011–2012 m.
2011–2012 m.
2012–2013 m.
2013–2014 m.
2013–2014 m.
2012–2013 m.
2015–2016 m.
2015–2016 m.
2015–2016 m.
2015–2016 m.
2015–2016 m.
2016–2017 m.
2011–2012 m.
2011–2012 m.
2012–2013 m.
2013–2014 m.
2013–2014 m.
2013–2014 m.
2017–2018 m.
2017–2018 m.
Pastabos:
1. Abu pavadinimai – „Università degli studi di (miestas)“ ir „Università di (miestas)“ – yra lygiaverčiai, jais nurodomas tas pats universitetas.
2. Nuo 2016 m. spalio mėn. pavadinimas pakeistas į „Università degli Studi della Campania „Luigi Vanvitelli“.
3. Iki 2008–2009 m.
4. Iki 2003–2004 m.
5. Iki 2003–2004 m.
6. Iki 2004–2005 m.
7. Iki 2008–2009 m.
8. Iki 2004–2005 m.
9. Iki 2008–2009 m.
10. Iki 2009–2010 m.
11. Iki 2009–2010 m.
12. Iki 2009–2010 m.
13. Iki 2009–2010 m.
14. Išduotiems iki 2021 m. sausio 1 d.
15. Formalios kvalifikacijos įrodymai pavadinimu „Diploma de licenţă“ išduoti tik 2017 m. studijas baigusiems absolventams.
16. Iki 2022 m. vasario 28 d.
17. Nuo 2022 m. gegužės 1 d. pavadinimas pakeistas į „South East Technological University“.
18. Nuo 2011 m. birželio 2 d. pavadinimas pakeistas iš „Kunstakademiets Arkitektskole i København“ į „Det Kongelige Danske Kunstakademis Skoler for Arkitektur, Design og  […]
19. Nuo 2006 m. kovo 1 d. pavadinimas pakeistas iš „Arkitektskolen i Århus“ į „Arkitektskolen Aarhus“.
20. Nuo 2021 m. pavadinimas pakeitas iš „ESG/Escola Superior Gallaecia“ į „UPT - Universidade Portucalense Infante D. Henrique“.
________________
Priedo pakeitimai:
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo
įstatymo
4 priedas
ĮGYTOS TEISĖS, TAIKOMOS PROFESIJOMS, PRIPAŽĮSTAMOMS PAGAL BŪTINIAUSIŲ RENGIMO REIKALAVIMŲ DERINIMĄ
4. Architektų, kurie naudojasi pagal šio įstatymo 47 straipsnio 1 ir 2 dalis įgytomis teisėmis, formalios kvalifikacijos įrodymai
Lentelė. Architektų formalios kvalifikacijos įrodymų pavadinimai
Eil.
Nr.
Valstybė
Formalios kvalifikacijos įrodymai
Atskaitos akademiniai metai
1.
Belgija / België / Belgique / Belgien
– Diplomai, kuriuos išdavė nacionalinės aukštosios architektūros mokyklos arba nacionaliniai architektūros institutai (architekte – architect);
– diplomai, kuriuos išdavė Haselto provincijos aukštoji architektūros mokykla (architect);
– diplomai, kuriuos išdavė Karališkosios dailės akademijos (architecte – architect);
– diplomai, kuriuos išdavė „écoles Saint-Luc“ (architecte – architect);
– universiteto civilinės inžinerijos diplomai, prie kurių pridedamas Architektų asociacijos išduotas profesinio mokymosi pažymėjimas, jo turėtojui suteikiantis architekto […]
– architektūros diplomai, kuriuos išdavė centrinės arba valstybinės architektūros egzaminų komisijos (architecte – architect);
– civilinės inžinerijos (architektūros) diplomai ir architektūros (inžinerijos) diplomai, kuriuos išdavė universitetų taikomųjų mokslų fakultetai ir Monso politechnikos f […]
1987–1988 m.
2.
Bulgarija / България
Diplomai, išduoti akredituotų aukštojo mokslo įstaigų ir suteikiantys šias architekto (архитект), statybos inžinieriaus (cтроителен инженер) ar inžinieriaus (инженер) kva […]
– Architektūros, statybos inžinerijos ir geodezijos universitetas – Sofija: specializacija – urbanistika ir architektūra (Университет за архитектура, строителство и геоде […]
– technikos universitetų ir aukštojo mokslo įstaigų išduoti statybos diplomai šiose srityse: elektros ir šilumos technika („електро- и топлотехникатa“), telekomunikacijų  […]
Siekiant užsiimti dizaino veikla architektūros ir statybos srityse, prie diplomų turi būti pridedama: teisinio veiksnumo dizaino srityje pažymėjimas („придружени от удост […]
2009–2010 m.
3.
Čekijos Respublika / Česká republika
– Diplomai, kuriuos išdavė Čekijos technikos universiteto Prahoje („České vysoké učení technické“) fakultetai:
Architektūros ir pastatų statybos fakultetas („Vysoká škola architektury a pozemního stavitelství“) (iki 1951 m.);
Architektūros ir pastatų statybos fakultetas („Fakulta architektury a pozemního stavitelství“) (nuo 1951 m. iki 1960 m.);
Civilinės inžinerijos fakultetas („Fakulta stavební“) (nuo 1960 m.) šiose studijų srityse: pastatų statyba ir struktūra, pastatų statyba, statyba ir architektūra, archite […]
Architektūros fakultetas („Fakulta architektury“) (nuo 1976 m.) šiose studijų srityse: architektūra, miestų planavimas ir žemėtvarka, ar studijų programoje architektūra i […]
– diplomai, kuriuos išdavė „Vysoká škola technická Dr. Edvarda Beneše“ (iki 1951 m.) architektūros ir statybos srityje;
– diplomai, kuriuos išdavė „Vysoká škola stavitelství v Brně“ (nuo 1951 m. iki 1956 m.) architektūros ir statybos srityje;
– diplomai, kuriuos išdavė „Vysoké učení technické v Brně“, Architektūros fakultetas („Fakulta architektury“) (nuo 1956 m.) architektūros ir miestų planavimo srityje ar C […]
– diplomai, kuriuos išdavė „Vysoká škola báňská – Technická univerzita Ostrava“, Civilinės inžinerijos fakultetas („Fakulta stavební“) (nuo 1997 m.) konstrukcijos ir arch […]
– diplomai, kuriuos išdavė „Technická univerzita v Liberci“, Architektūros fakultetas („Fakulta architektury“) (nuo 1994 m.) architektūros ir miestų planavimo studijų pro […]
– diplomai, kuriuos išdavė „Akademie výtvarných umění v Praze“ vaizduojamojo meno programos architektūrinio dizaino studijų srityje;
– diplomai, kuriuos išdavė „Vysoká škola umělecko-průmyslová v Praze“ vaizduojamojo meno programos architektūros studijų srityje;
– suteikiantis teisę dirbti pažymėjimas, kurį išdavė „Česká komora architektů“, nenurodydama konkrečios srities arba pastatų statybos srityje
2006–2007 m.
4.
Danija / Danmark
– Diplomai, kuriuos išdavė Kopenhagos ir Orhuso nacionalinės architektūros mokyklos (architekt);
– registracijos pažymėjimas, kurį išdavė Architektūros taryba pagal 1975 m. gegužės 28 d. įstatymą Nr. 202 (registreret arkitekt);
– diplomai, kuriuos išdavė Aukštosios civilinės inžinerijos mokyklos (bygningskonstruktór). Prie jų pridedamas kompetentingų institucijų išduotas pažymėjimas, patvirtinan […]
1987–1988 m.
5.
Vokietija / Deutschland
– Diplomai, kuriuos išdavė dailės institutai (Dipl.-Ing., Architekt (HfbK);
– diplomai, kuriuos išdavė „Technische Hochschulen“, technikos universitetų ar universitetų architektūros katedros (Architektur / Hochbau), tiek, kiek šios institucijos s […]
– diplomai, kuriuos išdavė „Fachhochschulen“ architektūros katedros (Architektur / Hochbau) tiek, kiek šios institucijos susijungia į „Gesamthochschulen“, „Gesamthochschu […]
>>> – diplomai (Prűfungszeugnisse), kuriuos iki 1973 m. sausio 1 d. išdavė „Ingenieurschulen“ ir „Werkkunstschulen“ architektūros katedros. Prie jų pridedamas kompetentingos institucijos išduotas pažymėjimas, patvirtinantis, kad atitinkamas asmuo išlaikė formalios kvalifikacijos egzaminą. Į šį pažymėjimą įeina kandidato sudarytų ir įvykdytų planų patvirtinimas per paskutiniuosius šešerius šio įstatymo 44 straipsnyje nurodytos tikrosios praktikos metus
1987–1988 m.
6.
Estija / Eesti
– Architektūros studijų diplomai, kuriuos išdavė Estijos menų akademijos Architektūros fakultetas nuo 1996 m. (diplom arhitektuuri erialal, väljastatud Eesti Kunstiakadee […]
2006–2007 m.
7.
Graikija /
Eλλάς
– Inžinerijos / architektūros diplomai, kuriuos išdavė Atėnų Metsovion Polytechnion. Prie jų pridedamas Graikijos technikos rūmų išduotas pažymėjimas, suteikiantis teisę  […]
– inžinerijos / architektūros diplomai, kuriuos išdavė Salonikų Aristotelion Panepistimion. Prie jų pridedamas Graikijos technikos rūmų išduotas pažymėjimas, suteikiantis […]
– inžinerijos / civilinės inžinerijos diplomai, kuriuos išdavė Atėnų Metsovion Polytechnion. Prie jų pridedamas Graikijos technikos rūmų išduotas pažymėjimas, suteikianti […]
– inžinerijos / civilinės inžinerijos diplomai, kuriuos išdavė Salonikų Aristotelion Panepistimion. Prie jų pridedamas Graikijos technikos rūmų išduotas pažymėjimas, sute […]
– inžinerijos / civilinės inžinerijos diplomai, kuriuos išdavė Panepistimion Thrakis. Prie jų pridedamas Graikijos technikos rūmų išduotas pažymėjimas, suteikiantis teisę […]
– inžinerijos / civilinės inžinerijos diplomai, kuriuos išdavė Panepistimion Patron. Prie jų pridedamas Graikijos technikos rūmų išduotas pažymėjimas, suteikiantis teisę  […]
1987–1988 m.
8.
Ispanija /
España
Formali architekto kvalifikacija (título oficial de arquitecto), kurią suteikė Švietimo ir mokslo ministerija arba universitetai
1987–1988 m.
9.
Prancūzija / France
– Valstybinis architekto diplomas, kurį iki 1959 m. išdavė Švietimo ministerija, o vėliau – Kultūros ministerija (architecte DPLG);
– diplomai, kuriuos išdavė „École spéciale d'architecture“ (architecte DESA);
– diplomai, kuriuos nuo 1955 m. išdavė „École nationale supérieure des Arts et Industries de Strasbourg“ (buvusios „École nationale d'ingénieurs de Strasbourg“) Architekt […]
1987–1988 m.
10.
Kroatija /
Hrvatska
– Diplomas „magistar inženjer arhitekture i urbanizma / magistra inženjerka arhitekture i urbanizma“, kurį suteikė Arhitektonski fakultet Sveučilišta u Zagrebu;
– diplomas „magistar inženjer arhitekture / magistra inženjerka arhitekture“, kurį suteikė Građevinsko-arhitektonski fakultet Sveučilišta u Splitu;
– diplomas „magistar inženjer arhitekture / magistra inženjerka arhitekture“, kurį suteikė Fakultet građevinarstva, arhitekture i geodezije Sveučilišta u Splitu;
– diplomas „diplomirani inženjer arhitekture“, kurį suteikė Arhitektonski fakultet Sveučilišta u Zagrebu;
– diplomas „diplomirani inženjer arhitekture / diplomirana inženjerka arhitekture“, kurį suteikė Građevinsko-arhitektonski fakultet Sveučilišta u Splitu;
– diplomas „diplomirani inženjer arhitekture / diplomirana inženjerka arhitekture“, kurį suteikė Fakultet građevinarstva, arhitekture i geodezije Sveučilišta u Splitu;
– diplomas „diplomirani arhitektonski inženjer“, kurį suteikė Arhitektonski fakultet Sveučilišta u Zagrebu;
– diplomas „inženjer“, kurį suteikė Arhitektonski fakultet Sveučilišta u Zagrebu;
– diplomas „inženjer“, kurį suteikė Arhitektonsko-građevinsko-geodetski fakultet Sveučilišta u Zagrebu baigus studijas Arhitektonski odjel Arhitektonsko-građevinsko-geode […]
– diplomas „inženjer“, kurį suteikė Tehnički fakultet Sveučilišta u Zagrebu baigus studijas Arhitektonski odsjek Tehničkog fakulteta;
– diplomas „inženjer“, kurį suteikė Tehnički fakultet Sveučilišta u Zagrebu baigus studijas Arhitektonsko-inženjerski odjel Tehničkog fakulteta;
– diplomas „inženjer arhitekture“, kurį suteikė Arhitektonski fakultet Sveučilišta u Zagrebu.
Visi diplomai pateikiami kartu su Kroatijos architektų rūmų (Hrvatska komora arhitekata) nario pažymėjimu, išduotu Kroatijos architektų rūmų (Zagrebas)
Treti akade-miniai metai po įstojimo į Europos Sąjungą datos
11.
Airija /
Ireland
– Architektūros bakalauro laipsnis, kurį Dublino universiteto koledžo architektūros absolventams suteikia Airijos nacionalinis universitetas (B Arch. (NUI);
– mokslo laipsnį patvirtinantis architektūros diplomas, kurį išduoda Technologijos koledžas, Boltono gatvė, Dublinas (Dipl. Arch.);
– Airijos karališkojo architektūros instituto asociacijos pažymėjimas (ARIAI);
– Airijos karališkojo architektūros instituto narystės pažymėjimas (MRIAI)
1987–1988 m.
12.
Italija /
Italia
– Diplomai, kuriuos išdavė Venecijos ir Kalabrijos srities universitetai, politechnikos institutai ir architektūros institutai – „laurea in architettura“. Prie jų prideda […]
– pastatų statybos diplomai, kuriuos išduoda universitetai ir politechnikos institutai – „laurea in ingegneria“. Prie jų pridedamas diplomas, suteikiantis teisę jo turėto […]
1987–1988 m.
13.
Kipras /
Κύπρος
Registracijos Architektų registre pažymėjimas, kurį išdavė Kipro mokslo ir technikos rūmai (ETEK) (Βεβαίωση Εγγραφής στο Μητρώο Αρχιτεκτόνων που εκδίδεται από το Επιστηµο […]
2006–2007 m.
14.
Latvija
Architekto diplomas, kurį išdavė Latvijos valstybinio universiteto Civilinės inžinerijos fakulteto Architektūros departamentas iki 1958 m., Rygos politechnikos instituto  […]
2006–2007 m.
15.
Lietuva
– Inžinieriaus architekto ir (arba) architekto diplomai, kuriuos išdavė Kauno politechnikos institutas iki 1969 m.;
– architekto ir (arba) architektūros bakalauro ir (arba) architektūros magistro diplomai, kuriuos išdavė Vilniaus inžinerinis statybos institutas iki 1990 m., Vilniaus te […]
– specialisto, baigusio architektūros kursus ir (arba) architektūros bakalauro ir (arba) architektūros magistro kursus, diplomai, kuriuos išdavė LTSR Valstybinis dailės i […]
– architektūros bakalauro ir (arba) architektūros magistro diplomai, kuriuos išdavė Kauno technologijos universitetas nuo 1997 m. Visi šie diplomai pateikiami kartu su at […]
2006–2007 m.
16.
Vengrija / Magyaror-szág
– Architektūros, architektūros magistro diplomas („okleveles építészmérnök“ diplomas), kurį išdavė universitetas;
– architektūros ir pastatų statybos magistro diplomas („okleveles építész tervező művész“ diplomas), kurį išdavė universitetas
2006–2007 m.
17.
Malta
– Perit: Lawrja ta' Perit diplomas, išduotas Universita´ ta' Malta, kuris suteikia teisę įsiregistruoti kaip „Perit“
2006–2007 m.
18.
Nyderlandai /
Nederland
– Pažymėjimas, nurodantis, kad jo turėtojas išlaikė egzaminą architekto mokslo laipsniui gauti, kurį suteikia Delfto ir Eindhoveno technikos koledžų architektūros katedro […]
– diplomai, kuriuos išdavė valstybės pripažintos architektūros akademijos (architect);
– diplomai, kuriuos iki 1971 m. išdavė buvę architektūros koledžai (Hoger Bouwkunstonderricht) (architect HBO);
– diplomai, kuriuos iki 1970 m. išdavė buvę architektūros koledžai (voortgezet Bouwkunstonderricht) (architect VBO);
– pažymėjimas, nurodantis, kad atitinkamas asmuo išlaikė egzaminą, kurį organizavo „Bond van Nederlandse Architecten“ architektų taryba (Olandijos architektų ordinas, BNA […]
– Architektūros instituto fondo („Stichting Instituut voor Architectuur“) diplomas (IVA), išduotas baigus šio fondo organizuojamas studijas, trunkančias ilgiau nei ketver […]
>>> – kompetentingos institucijos išduotas pažymėjimas, nurodantis, kad iki 1985 m. rugpjūčio 5 d. atitinkamas asmuo išlaikė „Kandidaat in de bouwkunde“ egzaminą mokslo laipsniui gauti, kurį surengė Delfto ir Eindhoveno technikos koledžai, ir ne trumpiau nei penkerius metus iki pat tos dienos jis vertėsi architekto veikla, kurios pobūdis ir reikšmė pagal Nyderlandų reikalavimus užtikrina, kad jis yra pakankamai kompetentingas verstis šia veikla (architect);
>>> – pažymėjimas, kompetentingos institucijos išduotas tik tiems asmenims, kurie iki 1985 m. rugpjūčio 5 d. sulaukė 40 metų, patvirtinantis, kad ne trumpiau nei penkerius metus iki pat tos dienos atitinkamas asmuo vertėsi architekto veikla, kurios pobūdis ir reikšmė pagal Nyderlandų reikalavimus garantuoja, kad jis yra pakankamai kompetentingas verstis šia veikla (architect);
– septintojoje ir aštuntojoje pastraipoje minimi pažymėjimai nebeturi būti pripažįstami nuo tos dienos, kai Nyderlanduose įsigalioja įstatymai ir kiti teisės aktai, regla […]
1987–1988 m.
19.
Austrija / Österreich
– Vienos ir Graco technologijos universitetų, Insbruko universiteto Statybos inžinerijos („Bauingenieurwesen“) ir architektūros („Architektur“) fakulteto išduoti diplomai […]
– „Bodenkultur“ universiteto išduoti „Kulturtechnik und Wasserwirtschaft“ studijų diplomai;
– Vienos universiteto Taikomojo meno kolegijos išduoti architektūros studijų diplomai;
– Vienos dailės akademijos išduoti architektūros studijų diplomai;
– aukštesniųjų technikos kolegijų arba statybos technikos kolegijų išduoti sertifikuotų inžinierių (Ing.) diplomai su „Baumeister“ licencija, patvirtinančia ne trumpesnę  […]
– Linco meninio ir pramoninio profesinio rengimo universitetinės kolegijos išduoti architektūros studijų diplomai;
– pagal Statybos technikų įstatymą (Ziviltechnikergesetz, BGBl. Nr. 156/1994) išduoti statybos inžinierių ar inžinierių konsultantų statybos srityje kvalifikacijos („Hoch […]
1997–1998 m.
20.
Lenkija / Polska
Diplomai, kuriuos išdavė šie architektūros fakultetai:
– Varšuvos technologijos universiteto Architektūros fakultetas Varšuvoje (Politechnika Warszawska, Wydział Architektury); profesinį architekto vardą: inżynier architekt,  […]
– Krokuvos technologijos universiteto Architektūros fakultetas Krokuvoje (Politechnika Krakowska, Wydział Architektury); profesinį architekto vardą magister inżynier arch […]
– Vroclavo technologijos universiteto Architektūros fakultetas Vroclave (Politechnika Wrocławska, Wydział Architektury); profesinį architekto vardą: inżynier architekt, m […]
– Silezijos technologijos universiteto Architektūros fakultetas Glivicėse (Politechnika Śląska, Wydział Architektury); profesinį architekto vardą: inżynier architekt; mag […]
– Poznanės technologijos universiteto Architektūros fakultetas Poznanėje (Politechnika Poznańska, Wydział Architektury); profesinį architekto vardą: inżynier architektury […]
– Gdansko technikos universiteto Architektūros fakultetas Gdanske (Politechnika Gdańska, Wydział Architektury); profesinį architekto vardą magister inżynier architekt (nu […]
– Balstogės technikos universiteto Architektūros fakultetas Balstogėje (Politechnika Białostocka, Wydział Architektury); profesinį architekto vardą magister inżynier arch […]
– Lodzės technikos universiteto Civilinės inžinerijos, architektūros ir aplinkos inžinerijos fakultetas Lodzėje (Politechnika Łódzka, Wydział Budownictwa, Architektury i  […]
– Ščecino technikos universiteto Civilinės inžinerijos ir architektūros fakultetas Ščecine (Politechnika Szczecińska, Wydział Budownictwa i Architektury); profesinį archi […]
Prie visų šių diplomų pridedamas narystės pažymėjimas, kurį išduoda atitinkamo regiono architektų rūmai Lenkijoje ir kuris suteikia teisę Lenkijoje verstis veikla archite […]
2006–2007 m.
21.
Portugalija / Portugal
– diplomas „diploma do curso especial de arquitectura“, kurį išdavė Lisabonos ir Porto dailės mokyklos;
– architekto diplomas „diploma de arquitecto“, kurį išdavė Lisabonos ir Porto dailės mokyklos;
– diplomas „diploma o curso de arquitectura“, kurį išdavė Lisabonos ir Porto aukštosios dailės mokyklos;
– diplomas „diploma de licenciatura em arquitectura“, kurį išdavė Lisabonos aukštoji dailės mokykla;
– diplomas „carta de curso de licenciatura em arquitectura“, kurį išdavė Lisabonos technikos universitetas ir Porto universitetas;
– civilinės inžinerijos universiteto diplomas, kurį išdavė Lisabonos technikos universiteto Aukštojo technikos mokslo institutas (licenciatura em engenharia civil);
– civilinės inžinerijos universiteto diplomas, kurį išdavė Porto universiteto Inžinerijos (de Engenharia) fakultetas (licenciatura em enegenharia civil);
– civilinės inžinerijos universiteto diplomas, kurį išdavė Koimbros universiteto Mokslų ir technologijos fakultetas (licenciatura em enegenharia civil);
– civilinės inžinerijos (gamybos) universiteto diplomas, kurį išdavė Minjo universitetas (licenciatura em enegenharia civil, produção)
1987–1988 m.
22.
Rumunija / România
Bukarešto architektūros ir urbanistikos universitetas „Ion Mincu“ (Universitatea de Arhitectură şi Urbanism „Ion Mincu“ Bucureşti):
– 1953–1966 m.: Bukarešto architektūros institutas „Ion Mincu“ (Institutul de Arhitectură „Ion Mincu“ Bucureşti), architektas (Arhitect);
– 1967–1974 m.: Bukarešto architektūros institutas „Ion Mincu“ (Institutul de Arhitectură „Ion Mincu“ Bucureşti), architekto diplomas, specializacija – architektūra (Dipl […]
– 1975–1977 m.: Bukarešto architektūros institutas „Ion Mincu“, Architektūros fakultetas (Institutul de Arhitectură „Ion Mincu“ Bucureşti, Facultatea de Arhitectură), arc […]
– 1978–1991 m.: Bukarešto architektūros institutas „Ion Mincu“, Architektūros ir sisteminimo fakultetas (Institutul de Arhitectură „Ion Mincu“ Bucureşti, Facultatea de Ar […]
– 1992–1993 m.: Bukarešto architektūros institutas „Ion Mincu“, Architektūros ir urbanistikos fakultetas (Institutul de Arhitectură „Ion Mincu“ Bucureşti, Facultatea de A […]
– 1994–1997 m.: Bukarešto architektūros institutas „Ion Mincu“, Architektūros ir urbanistikos fakultetas (Institutul de Arhitectură „Ion Mincu“ Bucureşti, Facultatea de A […]
– 1998–1999 m.: Bukarešto architektūros institutas „Ion Mincu“, Architektūros fakultetas (Institutul de Arhitectură „Ion Mincu“ Bucureşti, Facultatea de Arhitectură), Lic […]
– nuo 2000 m.: Bukarešto architektūros ir urbanistikos universitetas „Ion Mincu“, Architektūros fakultetas (Universitatea de Arhitectură şi Urbanism „Ion Mincu“ Bucureşti […]
Klužo-Napokos technikos universitetas (Universitatea Tehnică din Cluj-Napoca):
– 1990–1992 m.: Klužo-Napokos technikos universitetas, Civilinės inžinerijos fakultetas (Institutul Politehnic din Cluj-Napoca, Facultatea de Construcţii), architekto dip […]
– 1993–1994 m.: Klužo-Napokos technikos universitetas, Civilinės inžinerijos fakultetas (Universitatea Tehnică din Cluj-Napoca, Facultatea de Construcţii), architekto dip […]
– 1994–1997 m.: Klužo-Napokos technikos universitetas, Civilinės inžinerijos fakultetas (Universitatea Tehnică din Cluj-Napoca, Facultatea de Construcţii), Licenţă diplom […]
– 1998–1999 m.: Klužo-Napokos technikos universitetas, Architektūros ir urbanistikos fakultetas (Universitatea Tehnică din Cluj-Napoca, Facultatea de Arhitectură şi Urban […]
– nuo 2000 m.: Klužo-Napokos technikos universitetas, Architektūros ir urbanistikos fakultetas (Universitatea Tehnică din Cluj-Napoca, Facultatea de Arhitectură şi Urbani […]
„Gh. Asachi“ technikos universitetas Jasuose (Universitatea Tehnică „Gh. Asachi“ Iaşi):
– 1993 m.: „Gh. Asachi“ technikos universitetas Jasuose, Civilinės inžinerijos ir architektūros fakultetas (Universitatea Tehnică „Gh. Asachi“ Iaşi, Facultatea de Constru […]
– 1994–1999 m.: „Gh. Asachi“ technikos universitetas Jasuose, Civilinės inžinerijos ir architektūros fakultetas (Universitatea Tehnică „Gh. Asachi“ Iaşi, Facultatea de Co […]
– 2000–2003 m.: „Gh. Asachi“ technikos universitetas Jasuose, Civilinės inžinerijos ir architektūros fakultetas (Universitatea Tehnică „Gh. Asachi“ Iaşi, Facultatea de Co […]
– nuo 2004 m.: „Gh. Asachi“ technikos universitetas Jasuose, Architektūros fakultetas (Universitatea Tehnică „Gh. Asachi“ Iaşi, Facultatea de Arhitectură), architekto dip […]
Timišoaros politechnikos universitetas (Universitatea Politehnica din Timişoara):
– 1993–1995 m.: Timišoaros technikos universitetas, Civilinės inžinerijos fakultetas (Universitatea Tehnică din Timişoara, Facultatea de Construcţii), architekto diplomas […]
– 1995–1998 m.: Timišoaros politechnikos universitetas, Civilinės inžinerijos fakultetas (Universitatea Politehnica din Timişoara, Facultatea de Construcţii), Licenţă dip […]
– 1998–1999 m.: Timišoaros politechnikos universitetas, Civilinės inžinerijos ir architektūros fakultetas (Universitatea Politehnica din Timişoara, Facultatea de Construc […]
– nuo 2000 m.: Timišoaros politechnikos universitetas, Civilinės inžinerijos ir architektūros fakultetas (Universitatea Politehnica din Timişoara, Facultatea de Construcţ […]
Oradios universitetas (Universitatea din Oradea):
– 2002 m.: Oradios universiteto Aplinkos apsaugos fakultetas (Universitatea din Oradea, Facultatea de Protecţia Mediului), architekto diplomas, architektūros studijos, sp […]
– nuo 2003 m.: Oradios universiteto Architektūros ir civilinės inžinerijos fakultetas (Universitatea din Oradea, Facultatea de Arhitectură şi Construcţii), architekto dip […]
Bukarešto Spiru Haret universitetas (Universitatea Spiru Haret Bucureşti):
– nuo 2002 m.: Bukarešto Spiru Haret universitetas, Architektūros fakultetas (Universitatea Spiru Haret Bucureşti, Facultatea de Arhitectură), architekto diplomas, archit […]
2009–2010 m.
23.
Slovėnija / Slovenija
– universiteto architektūros diplomas, kurį išdavė Architektūros fakultetas („Univerzitetni diplomirani inženir arhitekture / univerzitetna diplomirana inženirka arhitekt […]
– universiteto diplomas, kurį išdavė technikos fakultetai, suteikdami „univerzitetni diplomirani inženir (univ.dipl.inž.) / univerzitetna diplomirana inženirka“ vardą. Pr […]
2006–2007 m.
24.
Slovakija / Slovensko
– architektūros ir pastatų statybos („architektúra a pozemné staviteľstvo“) studijų diplomas, kurį išdavė Slovakijos technikos universitetas (Slovenská vysoká škola techn […]
– architektūros („architektúra“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Architektūros ir pastatų statybos fakultetas (Fakulta architektúry a poze […]
– pastatų statybos („pozemné staviteľstvo“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Architektūros ir pastatų statybos fakultetas (Fakulta architek […]
– architektūros („architektúra“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Civilinės inžinerijos fakultetas (Stavebná fakulta, Slovenská vysoká škol […]
– pastatų statybos („pozemné stavby“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Civilinės inžinerijos fakultetas (Stavebná fakulta, Slovenská vysoká […]
– architektūros („architektúra“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Architektūros fakultetas (Fakulta architektúry, Slovenská vysoká škola te […]
– urbanistikos („urbanizmus“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Architektūros fakultetas (Fakulta architektúry, Slovenská vysoká škola techn […]
– pastatų statybos („pozemné stavby“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Civilinės inžinerijos fakultetas (Stavebná fakulta, Slovenská techni […]
– architektūros ir pastatų statybos („architektúra a pozemné stavby“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Civilinės inžinerijos fakultetas (St […]
– pastatų statybos – specializacija: architektūra („pozemné stavby – špecializácia: architektúra“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Civilin […]
– pastatų statybos ir architektūros („pozemné stavby a architektúra“) studijų diplomas, kurį išdavė Slovakijos technikos universiteto Civilinės inžinerijos fakultetas (St […]
– architektūros („architektúra“) studijų diplomas, kurį išdavė Vaizduojamojo meno ir dizaino akademija (Vysoká škola výtvarných umení) Bratislavoje nuo 1969 m. (vardas: A […]
– pastatų statybos („pozemné staviteľstvo“) studijų diplomas, kurį išdavė Technikos universiteto Civilinės inžinerijos fakultetas (Stavebná fakulta, Technická univerzita) […]
Prie visų išvardytų diplomų pridedamas:
– suteikiantis teisę dirbti pažymėjimas, kurį išdavė Slovakijos architektų rūmai (Slovenská komora architektov) Bratislavoje, nenurodydami konkrečios srities arba pastatų […]
– suteikiantis teisę dirbti pažymėjimas, kurį išdavė Slovakijos civilinių inžinierių rūmai (Slovenská komora stavebných inžinierov) Bratislavoje pastatų statybos srityje  […]
2006–2007 m.
25.
Suomija / Suomi / Finland
– technologijos universitetų ir Oulu universiteto architektūros fakultetų išduoti diplomai (arkkitehti / arkitekt);
– technologijos institutų išduoti diplomai (rakennusarkkitehti / byggnadsarkitekt)
1997–1998 m.
26.
Švedija / Sverige
– Karališkojo technologijos instituto Architektūros fakulteto, Chalmerso technologijos instituto ir Lundo universiteto Technologijos instituto išduoti diplomai (arkitekt, […]
– „Svenska Arkiteters Riksförbund“ (SAR) nario pažymėjimas, jeigu atitinkami asmenys yra įgiję išsilavinimą valstybėje, kurioje taikoma Europos Parlamento ir Tarybos dire […]
1997–1998 m.
27.
Jungtinė Karalystė / United Kingdom
– kvalifikacijos, suteikiamos išlaikius egzaminus:
– Karališkajame Britanijos architektūros institute;
– architektūros mokyklose, esančiose universitetuose, politechnikos universitetuose, koledžuose, akademijose, technologijos ir meno mokyklose, kurias nuo 1985 m. birželio […]
– pažymėjimas, nurodantis, kad jo turėtojas turi įgytą teisę turėti architekto profesinį vardą pagal 1931 m. Architektų registracijos akto 6 straipsnio 1 dalies a punktą, […]
– pažymėjimas, nurodantis, kad jo turėtojas turi įgytą teisę turėti architekto profesinį vardą pagal 1938 m. Architektų registracijos akto 2 straipsnį (architektas)
1987–1988 m.
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo
įstatymo
5 priedas
DOKUMENTAI IR PAŽYMĖJIMAI, KURIE GALI BŪTI REIKALINGI LAIKANTIS LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMO 50 STRAIPSNIO 1, 2 IR 3 […]
1. Dokumentai
a) Asmens pilietybę įrodantis dokumentas.
b) Asmens profesinę kompetenciją patvirtinančių dokumentų arba formalios kvalifikacijos įrodymų, suteikiančių teisę dirbti pagal atitinkamą profesiją, ir, kai taikoma, as […]
c) Šio įstatymo 17 straipsnyje minėtais atvejais reikiamas dokumentas apie profesinę patirtį ir jos trukmę, išduotas kilmės valstybės narės arba valstybės narės, iš kurio […]
d) Jeigu Lietuvos Respublikos kompetentinga institucija iš asmenų, siekiančių dirbti pagal reglamentuojamą profesiją, reikalauja dokumentų, patvirtinančių, kad tie asmeny […]
Jeigu kilmės valstybės narės arba valstybės narės, iš kurios atvyksta asmuo, kompetentingos institucijos neišduoda šiame punkte nurodytų dokumentų, tokie dokumentai pakei […]
e) Jeigu Lietuvos Respublikos kompetentinga institucija iš savo piliečių, siekiančių dirbti pagal reglamentuojamą profesiją, reikalauja asmens fizinę ar psichinę sveikatą […]
f) Jeigu Lietuvos Respublikos kompetentinga institucija iš savo piliečių, siekiančių dirbti pagal reglamentuojamą profesiją, reikalauja:
– asmens finansinės padėties patvirtinimo,
– patvirtinimo, kad asmuo yra apdraustas nuo finansinės rizikos, susijusios su jo profesiniais įsipareigojimais, laikantis Lietuvos Respublikoje galiojančių įstatymų ir k […]
g) Jeigu Lietuvos Respublikos kompetentinga institucija reikalauja iš savo piliečių, pateikiama pažyma, patvirtinanti, kad nebuvo nei trumpalaikiu, nei ilgalaikiu laikota […]
2. Pažymėjimai
Lietuvos Respublikos kompetentinga institucija gali numatyti, kad, be formalios kvalifikacijos įrodymų, rengimo reikalavimus atitinkantis asmuo privalo pateikti kilmės va […]
Lietuvos Respublikos
reglamentuojamų profesinių
kvalifikacijų pripažinimo įstatymo
6 priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2005 m. rugsėjo 7 d. Europos Parlamento ir Tarybos direktyva 2005/36/EB dėl profesinių kvalifikacijų pripažinimo su paskutiniais pakeitimais, padarytais 2025 m. liepos […]
2. 2018 m. birželio 28 d. Europos Parlamento ir Tarybos direktyva (ES) 2018/958 dėl proporcingumo patikros prieš priimant naujas profesijų reglamentavimo nuostatas.
______________________
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 45 straipsnio ir 5, 6, 8 priedų pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 18 straipsnio ir 1 priedo pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 9 ir 21 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 1, 2, 3, 5, 9, 12, 15, 21, 50, 51, 58, 59, 63, 64 straipsnių, 6 priedo pakei […]
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 9, 58, 59 straipsnių, 6 priedo pakeitimo ir Įstatymo papildymo 3-1 straipsni […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 1, 2, 5, 58, 59, 63 straipsnių ir 6 priedo pakeitimo ir Įstatymo papildymo 5 […]
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 29, 31 straipsnių ir 6 priedo pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 11, 29, 32, 42, 61 straipsnių, 3 ir 6 priedų pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo Nr. X-1478 36 straipsnio, 3 ir 6 priedų pakeitimo įstatymas

### xdf915c65d0a
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 2002-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x11c28821f37
Tool says: a time limit has passed.
Details: terminas 2006-11-22 ankstesnis už priėmimo datą 2008-04-03 | limit: 2006-11-22, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x5ea1ba234d2
Tool says: a time limit has passed.
Details: terminas 1973-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1973-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x16db5ecaffa
Tool says: a time limit has passed.
Details: terminas 1985-08-05 ankstesnis už priėmimo datą 2008-04-03 | limit: 1985-08-05, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xa1ac7fc3dc3
Tool says: a time limit has passed.
Details: terminas 1985-08-05 ankstesnis už priėmimo datą 2008-04-03 | limit: 1985-08-05, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

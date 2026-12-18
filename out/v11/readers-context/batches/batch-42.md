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

## Lietuvos Respublikos atliekų tvarkymo įstatymas
Citing article, whole:
3^3 straipsnis. Informacijos apie gaminiuose esančias chemines medžiagas teikimo tvarka
1. Kiekvienas gaminio tiekėjas, kaip apibrėžta Reglamento (EB) Nr. 1907/2006 3 straipsnio 33 punkte, naudodamasis Europos cheminių medžiagų agentūros suteiktomis duomenų teikimo priemonėmis ir formatu, turi teikti informaciją Europos cheminių medžiagų agentūrai pagal Reglamento (EB) Nr. 1907/2006 33 straipsnio 1 dalį. Informacija teikiama:
1) pirmą kartą gaminį tiekiant rinkai;
2) pirmą kartą gaminį tiekiant rinkai, po to kai gaminio sudėtyje esanti cheminė medžiaga įtraukiama į Kandidatinį autorizuotinų cheminių medžiagų sąrašą, sudarytą pagal Reglamento (EB) Nr. 1907/2006 59 straipsnio 1 dalį;
3) pasikeitus gaminio cheminei sudėčiai, kai ji lemia saugaus gaminio naudojimo ir (ar) atliekų tvarkymo reikalavimų ir (ar) priemonių pasikeitimus.
>>> 2. Šio straipsnio [[1 dalies]] reikalavimai netaikomi gaminių – strateginių prekių – tiekėjams, kai šiuos gaminius įsigyja Lietuvos Respublikos krašto apsaugos sistemos institucijos ir kitos institucijos, kai tai būtina gynybos tikslais.
Papildyta skirsniu:
ANTRASIS^3 SKIRSNIS
DRAUDIMAS PATEIKTI RINKAI TAM TIKRUS PLASTIKINIUS GAMINIUS

Cited place: in the same article, shown above.

OLDER EDITION (2021-07-01) of the cited article:
3^3 straipsnis. Informacijos apie gaminiuose esančias chemines medžiagas teikimo tvarka
1. Kiekvienas gaminio tiekėjas, kaip apibrėžta 2006 m. gruodžio 18 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 1907/2006 dėl cheminių medžiagų registracijos, įvertinimo, autorizacijos ir apribojimų (REACH), įsteigiančio Europos cheminių medžiagų agentūrą, iš dalies keičiančio Direktyvą 1999/45/EB bei panaikinančio Tarybos reglamentą (EEB) Nr. 793/93, Komisijos reglamentą (EB) Nr. 1488/94, Tarybos direktyvą 76/769/EEB ir Komisijos direktyvas 91/155/EEB, 93/67/EEB, 93/105/EB bei 2000/21/EB, su visais pakeitimais, 3 straipsnio 33 punkte, naudodamasis Europos cheminių medžiagų agentūros suteiktomis duomenų teikimo priemonėmis ir formatu, turi teikti informaciją Europos cheminių medžiagų agentūrai pagal Reglamento (EB) Nr. 1907/2006 33 straipsnio 1 dalį. Informacija teikiama:
1) pirmą kartą gaminį tiekiant rinkai;
2) pirmą kartą gaminį tiekiant rinkai, po to kai gaminio sudėtyje esanti cheminė medžiaga įtraukiama į Kandidatinį autorizuotinų cheminių medžiagų sąrašą, sudarytą pagal Reglamento (EB) Nr. 1907/2006 59 straipsnio 1 dalį;
3) pasikeitus gaminio cheminei sudėčiai, kai ji lemia saugaus gaminio naudojimo ir (ar) atliekų tvarkymo reikalavimų ir (ar) priemonių pasikeitimus.
2. Šio straipsnio 1 dalies reikalavimai netaikomi gaminių – strateginių prekių – tiekėjams, kai šiuos gaminius įsigyja Lietuvos Respublikos krašto apsaugos sistemos institucijos ir kitos institucijos, kai tai būtina gynybos tikslais.
Papildyta skirsniu:
Trečiasis skirsnis
ATLIEKŲ TVARKYMAS

Cited law (where the old text stands now), 2 straipsnis today:
2 straipsnis. Pagrindinės šio Įstatymo sąvokos
1. Aerobiškai skaidus plastikas – plastikas, turintis savo sudėtyje priedų, kuriems oksiduojantis jis skaidosi į mikrodaleles arba vyksta jo cheminis skilimas.
1^1. Alyva – mineralinė, pusiau sintetinė ar sintetinė tepimo arba pramoninė alyva, pavyzdžiui, vidaus degimo variklių ir pavarų dėžių alyva, tepimo alyva, turbinų, hidra […]
2. Alyvos atliekos – mineralinė, pusiau sintetinė ar sintetinė tepimo arba pramoninė alyva, nebetinkama naudoti pagal pirminę paskirtį, pavyzdžiui, naudota vidaus degimo  […]
3. Alyvos atliekų regeneravimas – perdirbimo būdas, kai valant alyvos atliekas gali būti gaminama bazinė alyva, visų pirma šalinant teršalus, oksidacijos produktus ir kit […]
4. Antrinės žaliavos – tiesiogiai perdirbti tinkamos atliekos ir perdirbti tinkamos iš atliekų gautos medžiagos.
5. Apmokestinamieji gaminiai – pagal Lietuvos Respublikos mokesčio už aplinkos teršimą įstatymą apmokestinami Mokesčio už aplinkos teršimą įstatymo 3 priede išvardyti gam […]
6. Atliekos – medžiaga ar daiktas, kurių turėtojas atsikrato, ketina ar privalo atsikratyti.
7. Atliekų apdorojimas – atliekų naudojimo ar šalinimo veikla, įskaitant jų paruošimą naudoti arba šalinti.
8. Atliekų darytojas – asmuo, dėl kurio veiklos susidaro atliekų (pirminis atliekų darytojas), arba asmuo, kuris atlieka pradinį atliekų apdirbimą, maišymą ar kitus veiks […]
8^1. Atliekų deginimo įrenginys – stacionarus arba mobilus techninis vienetas, įskaitant visą įrangą, kuris skirtas atliekoms termiškai apdoroti ir kurio pagaminta šiluma […]
9. Atliekų eksportuotojas – įmonė, kuri priima atliekas iš jų turėtojo, jas veža ir perduoda atliekų naudotojui į Europos Sąjungos valstybes nares ar Europos ekonominės e […]
10. Atliekų laikymas – naudoti skirtų nepavojingųjų atliekų laikymas iki apdorojimo ne ilgiau kaip trejus metus, naudoti skirtų pavojingųjų atliekų laikymas iki apdorojim […]
11. Atliekų naudojimas – veikla, kurios pagrindinis rezultatas yra atliekas sudarančių medžiagų naudojimas konkrečiai paskirčiai vietoj kitų medžiagų, arba veikla, kurios […]
11^1. Atliekų naudojimas medžiagoms gauti – atliekų naudojimo veikla, apimanti atliekų paruošimą pakartotinai naudoti, jų perdirbimą ir užpildymą atliekomis, išskyrus atl […]
11^2. Atliekų naudojimo įrenginys – stacionarus arba mobilus įrenginys ar įrenginių kompleksas, kuriame vykdomos atliekų naudojimo veiklos.
12. Atliekų perdirbimas – atliekų naudojimo veikla, kai atliekas sudarančios medžiagos perdirbamos į tos pačios ar kitos paskirties produktus ar medžiagas. Ši veikla apim […]
13. Atliekų rūšiavimas jų susidarymo vietoje – atliekų atskyrimas jų susidarymo vietoje atsižvelgiant į jų rūšį ir pobūdį, siekiant jas atskirai surinkti.
14. Atliekų surinkimas – atliekų paėmimas iš atliekų turėtojų, įskaitant rūšiuojamąjį atliekų surinkimą ir (ar) parengiamąjį laikymą iki atliekų surinkimo įrenginiuose, k […]
15. Atliekų susidarymo vieta – įrenginys ar teritorija, kurioje dėl ūkinės ar kitos veiklos susidaro atliekų.
16. Atliekų šalinimas – veikla, nepriskiriama prie atliekų naudojimo, net jei antrinis tokios veiklos rezultatas yra medžiagų ar energijos gavimas. Nebaigtinį atliekų šal […]
17. Atliekų turėtojas – atliekų darytojas arba asmuo, turintis atliekų.
18. Atliekų tvarkymas – atliekų surinkimas, vežimas, paruošimas naudoti, įskaitant pradinį apdorojimą, naudojimas ir šalinimas, šių veiklų organizavimas ir stebėsena, šal […]
19. Neteko galios nuo 2022-07-01.
20. Atliekų tvarkytojas – įmonė, kuri surenka ir (ar) veža, ir (ar) paruošia naudoti, įskaitant pradinį apdorojimą, ir (ar) naudoja, ir (ar) šalina atliekas, atlieka šių  […]
21. Atliekų vežėjas – įmonė, kuri priima atliekas iš jų turėtojo, jas veža ir perduoda atliekų naudotojui ar šalintojui.
22. Atliekų vežimas – atliekų paėmimas iš jų turėtojo, vežimas ir perdavimas atliekų naudotojui ar šalintojui.
22^1. Atskirai surenkamos atliekos – pagal rūšį ir pobūdį atskiriamos ir atskirai renkamos atliekos, įskaitant rūšiuojamuoju būdu renkamas atliekas.
23. Neteko galios nuo 2026-10-01
24. Neteko galios nuo 2026-10-01
24^1. Bendro atliekų deginimo įrenginio ir (ar) atliekų deginimo įrenginio valdytojas – juridinis asmuo, eksploatuojantis bendro atliekų deginimo įrenginį (ir) ar atliekų […]
24^2. Bendro atliekų deginimo įrenginys – stacionarus arba mobilus techninis vienetas, kurio pagrindinis tikslas yra energijos arba materialių produktų gamyba ir kuriam k […]
24^3. Biologinės atliekos – biologiškai skaidžios sodų ir parkų atliekos (pavyzdžiui, šakos, lapai, žolė), maisto ir virtuvės atliekos iš namų ūkių, biurų, restoranų, did […]
24^4. Biologiškai skaidus plastikas – plastikas, galintis fiziškai ir biologiškai suirti ir galiausiai suskilti į anglies dioksidą (CO2), biomasę ir vandenį ir atitinkant […]
25. Biologiškai skaidžios atliekos – bet kokios atliekos, kurios gali skaidytis ar būti suskaidytos aerobiniu ar anaerobiniu būdu.
26. Buitinės elektros ir elektroninės įrangos atliekos – buityje susidarančios, taip pat komerciniuose ir pramonės ūkio objektuose, institucijose ir kituose šaltiniuose s […]
26^1. Darnusis standartas – darnusis standartas, kaip apibrėžta 2012 m. spalio 25 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1025/2012 dėl Europos standartizaci […]
26^2. Didelę rinkos galią turinti mažmeninės prekybos įmonė (toliau – mažmeninės prekybos įmonė) – kaip apibrėžta Lietuvos Respublikos mažmeninės prekybos įmonių nesąžini […]
27. Elektros ir elektroninė įranga – įranga, kuriai tinkamai funkcionuoti reikalingos elektros srovės arba elektromagnetiniai laukai, ir įranga, skirta kurti, perduoti ar […]
28. Elektros ir elektroninės įrangos atliekos – elektros arba elektroninė įranga pagal šio straipsnio 6 dalį laikoma atliekomis, įskaitant visas jos sudedamąsias dalis ir […]
28^1. Europos standartas – kaip apibrėžta 2012 m. spalio 25 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1025/2012 dėl Europos standartizacijos, kuriuo iš dalies  […]
29. Gaminių atliekos – atliekos, kurios susidaro pasibaigus alyvos, elektros ir elektroninės įrangos, apmokestinamųjų gaminių, vienkartinių plastikinių gaminių (drėgnųjų  […]
30. Gaminių ir (ar) pakuočių atliekų sutvarkymą įrodantys dokumentai – Vyriausybės ar jos įgaliotos institucijos nustatyti dokumentai, patvirtinantys gaminių ir (ar) paku […]
31. Gaminių ir (ar) pakuočių atliekų sutvarkymas – gaminių ir (ar) pakuočių atliekų surinkimas ir perdirbimas arba gaminių ir (ar) pakuočių atliekų surinkimas ir naudojim […]
32. Gaminių ir (ar) pakuočių atliekų tvarkymo organizavimas – rašytinėmis sutartimis pagrįstas gaminių ir (ar) pakuočių atliekų surinkimo, vežimo, paruošimo naudoti ir pe […]
33. Gaminių atliekų tvarkymo organizavimo finansavimo sutartis – daugiašalė sutartis tarp savivaldybės (arba savivaldybės pavedimu – komunalinių atliekų tvarkymo sistemos […]
34. Gaminių platintojas – asmuo, įskaitant gamintoją ir (ar) importuotoją, tiekiantis Lietuvos Respublikos vidaus rinkai verslo tikslais alyvą, transporto priemones, elek […]
35. Gaminių naudojimas savo reikmėms – į Lietuvos Respublikos teritoriją įvežtų ar Lietuvos Respublikos teritorijoje pagamintų gaminių (elektros ir elektroninės įrangos,  […]
36. Gamintojas – teisės aktų nustatyta tvarka savo veiklą privalantis įregistruoti asmuo, kuris:
1) Lietuvos Respublikos teritorijoje gamina apmokestinamuosius gaminius ir (ar) pakuoja, net jeigu pakavimo operacijas sutartiniais pagrindais atlieka kitas asmuo, bet ko […]
2) Lietuvos Respublikos teritorijoje gamina ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais alyvą, arba
3) Neteko galios nuo 2026-10-01
4) gamina arba užsako projektuoti ar pagaminti elektros ir elektroninę įrangą ir savo vardu ar paženklintą savo ženklu atlygintinai perleidžia kitam asmeniui, naudodamas  […]
5) Lietuvos Respublikos teritorijoje gamina ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemones, arba
6) yra įsisteigęs Lietuvos Respublikoje ir, nepaisant naudojamo pardavimo būdo, be kita ko, pagal nuotolines sutartis, kaip apibrėžta Lietuvos Respublikos civiliniame kod […]
36^1. Gamintojo ir importuotojo atsakomybės principas (toliau – gamintojo atsakomybės principas) – gamintojams ir importuotojams taikomas principas, pagal kurį gamintojai […]
36^2. Neteko galios nuo 2022-07-01.
37. Įmonė šiame Įstatyme apibrėžiama kaip fizinis asmuo, vykdantis individualią veiklą, juridinis asmuo, kita organizacija ar jų padaliniai.
38. Importuotojas – teisės aktų nustatyta tvarka savo veiklą privalantis įregistruoti asmuo, kuris:
1) iš kitos valstybės narės ar trečiosios šalies įveža apmokestinamuosius gaminius ir (ar) bet kokių gaminių ar produktų pripildytas pakuotes į Lietuvos Respublikos terit […]
2) iš kitos valstybės narės ar trečiosios šalies įveža ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais alyvą, arba
3) Neteko galios nuo 2026-10-01
4) iš kitos valstybės narės ar trečiosios šalies įveža ir pirmą kartą tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais elektros ir elektroninę įrangą, naudodamas […]
5) yra įsisteigęs valstybėje narėje ar trečiojoje šalyje ir kuris, naudodamas nuotolinio ryšio priemones, Lietuvos Respublikos buitinės ar ne buitinės elektros ir elektro […]
6) iš kitos valstybės narės ar trečiosios šalies įveža ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemones, arba
7) yra įsisteigęs Lietuvos Respublikoje ir, nepaisant naudojamo pardavimo būdo, be kita ko, pagal nuotolines sutartis, kaip apibrėžta Civiliniame kodekse, vykdydamas prof […]
8) yra įsisteigęs valstybėje narėje ar trečiojoje šalyje ir nuotolinio ryšio priemonėmis, be kita ko, pagal nuotolines sutartis, kaip apibrėžta Civiliniame kodekse, vykdy […]
9) iš lizingo (finansinės nuomos) paslaugas teikiančios finansų įstaigos lizingo (finansinės nuomos) būdu įsigyja į Lietuvos Respublikos teritoriją importuotus ir (ar) įv […]
38^1. Išankstinis sutikimas dėl atliekų naudojimo įrenginio (toliau – išankstinis sutikimas) – pagal Reglamento (ES) 2024/1157 14 straipsnį atliekų tvarkytojui iš anksto  […]
38^2. Komunalinėms atliekoms nepriskiriamos buityje susidarančios atliekos – fizinių asmenų kasdienėje buities veikloje (išskyrus jų vykdomą ūkinę komercinę veiklą, versl […]
39. Komunalinės atliekos – mišrios ir atskirai surinktos buitinės (buityje susidarančios) atliekos, įskaitant popieriaus ir kartono, stiklo, metalų, plastiko, biologines, […]
39^1. Komunalinių atliekų tvarkymo lėšų administravimas – Lietuvos Respublikos vietos savivaldos įstatyme nustatyta tvarka savivaldybės ar savivaldybės pavedimu Lietuvos  […]
40. Komunalinių atliekų tvarkymo paslauga – viešoji paslauga, apimanti komunalinių atliekų ir komunalinėms atliekoms nepriskiriamų buityje susidarančių atliekų surinkimą, […]
41. Komunalinių atliekų tvarkymo paslaugos teikimo administravimas – savivaldybės veikla nustatant komunalinių atliekų tvarkymo paslaugos teikimo taisykles, priimant kitu […]
42. Komunalinių atliekų tvarkymo regionas – teritorija, apimanti daugiau negu vienos savivaldybės teritoriją, kurioje savivaldybės bendradarbiauja siekdamos užtikrinti ef […]
43. Komunalinių atliekų tvarkymo sistema – organizacinių, techninių ir teisinių priemonių visuma, susijusi su savivaldybių funkcijų įgyvendinimu atliekų tvarkymo srityje.
43^1. Komunalinių atliekų tvarkymo sistemą papildanti atliekų surinkimo sistema (toliau − papildanti atliekų surinkimo sistema) − atliekoms, kurios susidarė naudojant gam […]
44. Komunalinių atliekų tvarkymo sistemos administratorius – vienos, kelių ar visų į komunalinių atliekų tvarkymo regioną įeinančių savivaldybių įsteigtas juridinis asmuo […]
45. Laikinasis atliekų laikymas – pavojingųjų atliekų laikymas ne ilgiau kaip šešis mėnesius, o nepavojingųjų atliekų – ne ilgiau kaip vienus metus šių atliekų susidarymo […]
46. Leidimas – taršos integruotos prevencijos ir kontrolės leidimas arba taršos leidimas, rengiami ir išduodami teisės aktų nustatyta tvarka.
46^1. Maisto atliekos – atliekomis virtęs maistas, apibrėžtas 2002 m. sausio 28 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 178/2002, nustatančio maistui skirtų  […]
47. Medicininės atliekos – žmonių sveikatos priežiūros, gyvūnų sveikatos priežiūros ir su jomis susijusių mokslinių tyrimų atliekos.
47^1. Mišriosios komunalinės atliekos – buityje susidarančios įvairios, sumaišytos atliekos, likusios po pirminio atliekų rūšiavimo, neatskirtos pagal rūšį ir pobūdį atli […]
47^2. Namų ūkis – atskirai gyvenantis vienas fizinis asmuo arba grupė viename būste gyvenančių fizinių asmenų, kurie dalijasi išlaidas ir bendrai apsirūpina gyventi būtin […]
47^3. Neigiamą rinkos vertę turinčios atliekos – atliekos, kurių tvarkymo sąnaudos didesnės už pajamas, gaunamas pardavus šias atliekas ir (ar) iš jų gautas medžiagas.
49. Neteko galios nuo 2018-12-22
48. Ne keliais judantys mechanizmai – energijos šaltinį turintys mechanizmai, kurie veikdami yra mobilūs arba tarp stacionarių gretimų darbo vietų juda tolydžiai ar pusia […]
49. Nepavojingosios atliekos – visokios atliekos, nepriskiriamos pavojingosioms atliekoms.
50. Pakartotinis naudojimas – veikla, kai prie atliekų nepriskiriami produktai ar jų sudedamosios dalys vėl naudojami tam pačiam tikslui, kuriam buvo sukurti.
51. Pakuočių atliekos – pakuotės ir pakuočių medžiagos, pagal atliekų apibrėžimą priskiriamos atliekoms, išskyrus pakuočių gamybos atliekas.
52. Neteko galios nuo 2025-10-07
53. Paruošimas naudoti pakartotinai – atliekų naudojimo veikla, kai atliekomis tapę produktai ar jų sudedamosios dalys tikrinami, valomi ar taisomi, siekiant, kad būtų ti […]
53^1. Pateikimas rinkai – vienkartinio plastikinio gaminio, žvejybos įrankio, kurio sudėtyje yra plastiko, ir (ar) iš aerobiškai skaidaus plastiko pagaminto gaminio kiekv […]
54. Pavojingosios atliekos – atliekos, kurios pasižymi viena ar keliomis pavojingomis savybėmis, nurodytomis 2014 m. gruodžio 18 d. Komisijos reglamento (ES) Nr. 1357/201 […]
54^1. Plastikas – medžiaga, kurią sudaro polimeras, kaip jis apibrėžtas 2006 m. gruodžio 18 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 1907/2006 dėl cheminių medžiagų registracijos, įvertinimo, autorizacijos ir apribojimų (REACH), įsteigiančio Europos cheminių medžiagų agentūrą, iš dalies keičiančio Direktyvą 1999/45/EB bei panaikinančio Tarybos reglamentą (EEB) Nr. 793/93, Komisijos reglamentą (EB) Nr. 1488/94, Tarybos direktyvą 76/769/EEB ir Komisijos direktyvas 91/155/EEB, 93/67/EEB, 93/105/EB bei 2000/21/EB, 3 straipsnio 5 punkte, ir į kurią gali būti pridėta priedų ar kitų medžiagų bei kuri gali būti galutinių produktų pagrindinė struktūrinė sudedamoji dalis, išskyrus chemiškai nemodifikuotus gamtinius polimerus.
55. Pradinis apdorojimas – fizikiniai, terminiai, cheminiai ar biologiniai procesai, įskaitant rūšiavimą, kurių metu pakeičiamos atliekų savybės tam, kad sumažėtų jų tūri […]
56. Prekiautojas atliekomis – už atliekų pirkimą ir pardavimą atsakinga įmonė, įskaitant įmones, kurios atliekų neįsigyja fiziškai.
57. Prevencija – priemonės, kurių imamasi prieš produktui ar medžiagai tampant atliekomis ir kurios sumažina:
1) atliekų kiekį, įskaitant, kai produktas naudojamas pakartotinai ar pailginamas jo gyvavimo ciklas;
2) susidariusių atliekų neigiamą poveikį aplinkai ir žmonių sveikatai;
3) pavojingųjų medžiagų kiekį produktuose ir medžiagose.
58. Neigiamas poveikis – numatomas aplinkos ir visuomenės sveikatos pokytis, kurio poveikiui išvengti, sumažinti, kompensuoti ar jo padariniams likviduoti būtina numatyti […]
58^1. Regioninė kaina – trejų metų reguliavimo laikotarpiui savivaldybėms Valstybinės energetikos reguliavimo tarybos nustatoma komunalinių atliekų tvarkymo paslaugos kai […]
58^2. Regioninis atliekų tvarkymo centras – visų į komunalinių atliekų tvarkymo regioną įeinančių savivaldybių įsteigtas juridinis asmuo, valdantis regioninius komunalini […]
58^3. Regioniniai komunalinių atliekų tvarkymo įrenginiai – komunalinių atliekų tvarkymo regione naudojami komunalinių atliekų ir komunalinėms atliekoms nepriskiriamų bui […]
58^4. Reguliuojamoji kaina – valstybės reguliuojama regioninių atliekų tvarkymo centrų, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytojų komunalini […]
58^5. Reguliuojamoji veikla – regioninių atliekų tvarkymo centrų vykdomas komunalinių atliekų ir komunalinėms atliekoms nepriskiriamų buityje susidarančių atliekų tvarkym […]
58^6. Reguliuojamosios veiklos apskaitos sistema – reguliavimo veiklos tikslais naudojama regioninio atliekų tvarkymo centro, bendro atliekų deginimo įrenginių, atliekų d […]
58^7. Reguliuojamosios veiklos apskaitos sistemos patikra – regioniniams atliekų tvarkymo centrams, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytoj […]
58^8. Reguliuojamosios veiklos ataskaita – regioninių atliekų tvarkymo centrų, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytojų Valstybinei energet […]
58^9. Reguliuojamosios veiklos ataskaitų patikra – regioniniams atliekų tvarkymo centrams, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytojams audit […]
58^10. Rinkos vertės neturinčios atliekos – atliekos, kurių tvarkymo sąnaudos lygios pajamoms, gaunamoms pardavus šias atliekas ir (ar) iš jų gautas medžiagas.
59. Rūšiuojamasis atliekų surinkimas – atliekų surinkimas, kai jos atskiriamos pagal rūšį ir pobūdį siekiant palengvinti specialų tos rūšies ir pobūdžio atliekų apdorojim […]
60. Sąvartynas – atliekų šalinimo įrenginys, kur atliekos šalinamos ant žemės ar žemėje (po žeme). Prie sąvartynų taip pat priskiriami atliekų šalinimo įrenginiai, kuriuo […]
1) atliekos iškraunamos, kad būtų paruoštos pervežti į naudojimo, pradinio apdorojimo ar šalinimo vietas;
2) atliekos laikomos iki naudojimo ar pradinio apdorojimo trumpiau kaip trejus metus;
3) atliekos laikomos iki šalinimo trumpiau kaip vienus metus.
61. Stambi stacionarioji pramoninė įranga – tam tikram darbui atlikti naudojamas didelės apimties mašinų, įrangos ir (arba) komponentų komplektas, kurį tam tikroje pramon […]
62. Stambus stacionarusis įrenginys – keleto tipų aparatų ir tam tikrais atvejais kitų prietaisų didelės apimties komplektas:
1) kurį surenka, sumontuoja ir išmontuoja specialistai;
2) kurį numatyta nuolat naudoti kaip pastato arba konstrukcijos dalį iš anksto nustatytoje ir tam skirtoje vietoje;
3) kuris gali būti pakeistas tik tokiu pačiu specialiai suprojektuotu įrenginiu.
62^1. Šiukšlės – atliekos, išmestos viešose vietose (viešuose paplūdimiuose, vandens telkiniuose ir jų pakrantėse, miškuose, parkuose, skveruose, aikštelėse, stotelėse, p […]
62^2. Šiukšlių išrinkimas – šiukšlių pakėlimas, išgriebimas ar kitoks paėmimas iš viešų vietų (viešų paplūdimių, vandens telkinių ir jų pakrančių, miškų, parkų, skverų, a […]
63. Tarpininkas – atliekų naudojimą ar šalinimą kito vardu organizuojanti įmonė, įskaitant įmones, kurios atliekų neįsigyja fiziškai.
63^1. Techninė užduotis – Valstybinės energetikos reguliavimo tarybos kasmet iki kovo 31 dienos tvirtinamas ar pratęsiamas galioti dokumentas, o atliekant reguliuojamosio […]
63^2. Teigiamą rinkos vertę turinčios atliekos – atliekos, kurių tvarkymo sąnaudos mažesnės už pajamas, gaunamas pardavus šias atliekas ir (ar) iš jų gautas medžiagas.
64. Tiekimas Lietuvos Respublikos vidaus rinkai verslo tikslais – teisės aktų nustatyta tvarka savo veiklą privalančio įregistruoti asmens atliekamas į Lietuvos Respublik […]
64^1. Tiekimas rinkai – vienkartinio plastikinio gaminio, žvejybos įrankio, kurio sudėtyje yra plastiko, ir (ar) iš aerobiškai skaidaus plastiko pagaminto gaminio, skirto […]
65. Transporto priemonė – bet kokia transporto priemonė, priskiriama M1 klasei (ne mažiau kaip keturis ratus turinti transporto priemonė, skirta keleiviams vežti, kurioje […]
65^1. Užpildymas atliekomis – atliekų naudojimo veikla, kai nepavojingosios atliekos naudojamos iškastoms vietoms užpildyti arba inžineriniais tikslais kraštovaizdžiui fo […]
66. Transporto priemonės ardymas – atskirų transporto priemonės dalių, mazgų, mechanizmų, agregatų, sistemų išmontavimas, transporto priemonės sukarpymas, smulkinimas ar  […]
66^1. Transporto priemonių techninės priežiūros ir remonto paslaugas teikianti įmonė – įmonė, kuri:
1) atlieka procedūras ir technologinius procesus transporto priemonių (šioje dalyje transporto priemonė suprantama taip, kaip apibrėžta Lietuvos Respublikos saugaus eismo […]
2) pagal transporto priemonės valdytojo iškvietimą šios transporto priemonės buvimo vietoje atlieka šios transporto priemonės diagnostiką, padangų remontą ir (ar) keitimą […]
3) atlieka transporto priemonės sudedamųjų dalių, konstrukcijos, rėmo, kėbulo, paskirties, techninių savybių keitimą, kėbulo, rėmo ar laikančiųjų transporto priemonės kon […]
66^2. Vienkartinis plastikinis gaminys – vien arba iš dalies iš plastiko pagamintas gaminys, kuris nėra sukurtas, suprojektuotas ar pateiktas rinkai taip, kad per jo gyva […]
66^3. Žvejybos įrankis – žvejyboje arba akvakultūroje naudojamas daiktas ar įrenginys, skirtas jūrų biologiniams ištekliams žvejoti, sugauti ar auginti, arba jūros pavirš […]
66^4. Žvejybos įrankių atliekos – žvejybos įrankiai, kurių turėtojas atsikrato, ketina ar privalo atsikratyti, įskaitant bet kurias atskiras jų dalis ar medžiagas, kurios […]
67. Valstybė narė – Europos Sąjungos valstybė narė arba Europos ekonominės erdvės valstybė.
68. Neteko galios nuo 2025-10-07
68^1. Sąvokos „baterija“, „baterijų atliekos“, „gamintojo atsakomybę perimanti organizacija“, „nešiojamoji baterija“, „mažųjų transporto priemonių baterija“, „automobilių […]
68^2. Sąvoka „baterijų gamintojas“ suprantama kaip sąvoka „gamintojas“, kuri apibrėžiama Reglamento (ES) 2023/1542 3 straipsnio 1 dalies 47 punkte, o sąvoka „baterijų tie […]
69. Sąvoka „medicinos prietaisas“ suprantama kaip „medicinos prietaisas“ arba „priedas“, kuris atitinkamai apibrėžtas 1993 m. birželio 14 d. Tarybos direktyvos 93/42/EEB  […]
70. Sąvoka „maisto tvarkymo subjektas“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos maisto įstatyme.
71. Neteko galios nuo 2025-10-07
72. Sąvoka „strateginės prekės“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos strateginių prekių kontrolės įstatyme.
73. Sąvoka „tabako gaminys“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme.
74. Sąvoka „uosto priėmimo įrenginys“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos jūros aplinkos apsaugos įstatyme.
75. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Civiliniame kodekse, Lietuvos Respublikos pakuočių ir pakuočių atliekų tvarkymo įstatyme,  […]
ANTRASIS SKIRSNIS
ATLIEKŲ PREVENCIJOS IR TVARKYMO PRIORITETŲ EILIŠKUMAS

OLDER EDITION (2021-07-01) of the citing provision (3^3 str. 2 d.):
2. Šio straipsnio 1 dalies reikalavimai netaikomi gaminių – strateginių prekių – tiekėjams, kai šiuos gaminius įsigyja Lietuvos Respublikos krašto apsaugos sistemos institucijos ir kitos institucijos, kai tai būtina gynybos tikslais.
Papildyta skirsniu:
Trečiasis skirsnis
ATLIEKŲ TVARKYMAS

### 3f23be626828
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalies“ veda į  atliekų tvarkymo įstatymas 3^3 str. 1 d., bet tekstas, kuris ten buvo 2021-07-01 redakcijoje, dabar yra 2 str. 54^1 d.
Reference: „1 dalies“ at 3^3 str. 2 d.

---

## Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas
Citing article, whole:
25 straipsnis. Savivaldybės būsto ir pagalbinio ūkio paskirties pastatų pardavimo atvejai
>>> 1. Savivaldybei nuosavybės teise priklausantis būstas savivaldybės tarybos sprendimu parduodamas kaina, kuri nustatoma pagal rinkos vertę, apskaičiuotą Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka, ir kuri mažinama remiantis pardavimo metu Lietuvos statistikos departamento apskaičiuotu gyvenamųjų pastatų statybos sąnaudų elementų kainų pokyčiu, palyginti su 1998 m. liepos 1 d. gyvenamųjų pastatų statybos sąnaudų elementų kainomis. Šioje dalyje nustatyta tvarka apskaičiuota kaina papildomai mažinama 50 procentų. Savivaldybei nuosavybės teise priklausantis būstas parduodamas šiais atvejais:“
1) kai būstą perka nuomininkai, kuriems Butų privatizavimo įstatyme nustatyta tvarka Lietuvos Respublikos Seimo sudaryta Butų privatizavimo komisija iki 1998 m. liepos 1 d. buvo išdavusi leidimus privatizuoti nuomojamus būstus pagal Butų privatizavimo įstatymą;
2) kai būstą perka nuomininkai, kuriems teismo sprendimu pripažinta teisė privatizuoti jų nuomojamus būstus pagal Butų privatizavimo įstatymą;
3) kai būstą perka nuomininkai, kurie yra iškeldinti arba dėl kurių yra priimtas sprendimas iškeldinti juos iš avarinių būstų ir patalpų, įrašytų į griaunamų namų sąrašą pagal miesto (miestelio) plėtros planą arba į visuomenės poreikiams paimamų pastatų, kurių dėl to nebuvo galima privatizuoti pagal Butų privatizavimo įstatymą, sąrašą;
4) kai patalpų savininkai perka pagal Butų privatizavimo įstatymą privatizuotų būstų papildomą naudingąjį plotą, atsiradusį atlikus privatizuoto buto inventorizaciją, taip pat plotą, atsiradusį savivaldybės tarybos sutikimu išplėtus privatizuoto buto naudingąjį plotą arba sumažinus gyvenamojo namo bendrojo naudojimo patalpų plotą (bendrabučių privatizavimo ir pertvarkymo į butus atvejais);
5) kai Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka parduodami nuomos pagrindais suteikti būstai grįžusiems į Lietuvos Respubliką reabilituotiems politiniams kaliniams, tremtiniams ar jų našlėms (našliams) ir jų vaikams;
6) kai būstą perka nuomininkai, gyvenantys būstuose, kurie negrąžinti religinėms bendruomenėms ar bendrijoms, taip pat nuomininkai, kuriems suteikti kiti būstai, iškeldinus juos iš religinėms bendruomenėms ar bendrijoms grąžintų būstų;
7) atvejais, kurie yra nustatyti Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatyme ir (arba) kituose teisės aktuose, susijusiuose su jo įgyvendinimu.
>>> 2. Už rinkos vertę, apskaičiuotą pagal Turto ir verslo vertinimo pagrindų įstatymą, Civiliniame kodekse nustatyta tvarka įvertinus parduodamo objekto vertę pakeitusias nuomininko investicijas, savivaldybės tarybos sprendimu gali būti parduodami šie savivaldybei nuosavybės teise priklausantys būstai ir pagalbinio ūkio paskirties pastatai bei jų dalys:
1) kambariai ir butai, kuriuos sudaro tik viena patalpa su bendro naudojimo patalpų dalimi (ir jų priklausiniai), esantys iš dalies parduodamame bute ar gyvenamajame name, teikiant pirmenybę šio buto ar gyvenamojo namo bendraturčiams, taip pat patuštinti bendrabučių kambariai, kurie savivaldybės administracijos sprendimu gali būti priskirti greta esančių parduotų būstų savininkams, kad būtų sudarytos sąlygos bendrabučio kambarius pertvarkyti į butus;
2) būstų savininkų teisėtai naudojami pagalbinio ūkio paskirties pastatai, jų dalys (išskyrus laikinus pastatus), kitos pagalbinio ūkio paskirties patalpos, inžineriniai statiniai, teikiant pirmenybę šių būstų savininkams (bendraturčiams);
3) gyvenamųjų namų valdose esantys pagalbinio ūkio paskirties pastatai, jų dalys, teisėtai naudojami inžineriniai statiniai, šių namų savininkams teikiant pirmenybę pagal šio straipsnio 3 dalį;
4) būstų ir pagalbinio ūkio paskirties pastatų bendrosios dalinės nuosavybės dalis, tenkanti savivaldybės būstams ir pagalbinio ūkio paskirties pastatams, ar jos dalis pagal Civilinio kodekso 4.82 straipsnio 2 dalyje nustatytas sąlygas – bendraturčiams arba tretiesiems asmenims, kai ši bendrosios nuosavybės dalis ar jos dalis savivaldybės butų ir kitų patalpų valdytojo ar savininko pagal Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymą priimtu sprendimu yra pripažinta nereikalinga arba netinkama (negalima) naudoti reikmėms, susijusioms su valstybės ar savivaldybės butų ar kitų patalpų naudojimu. Parduodant bendrosios nuosavybės dalį, taikomos Civilinio kodekso 4.79 straipsnio nuostatos;
5) savivaldybės būstai, kurie nuomojami ne socialinio būsto nuomos sąlygomis ir kuriuose nuomininkai yra išgyvenę ne trumpiau kaip 5 metus nuo būsto nuomos sutarties sudarymo dienos, neatsižvelgiant į taikytas būsto nuomos sąlygas.
3. Jeigu ketinama pirkti pagalbinio ūkio paskirties pastatus, jų dalis, inžinerinius statinius, kurių pardavimas numatytas šio straipsnio 2 dalies 3 punkte, tų pastatų valdytojas privalo raštu tai pranešti gyvenamojo namo savininkams ir pasiūlyti juos įsigyti pagal šį įstatymą. Jeigu gyvenamojo namo savininkai per vieną mėnesį nuo pasiūlymo įsigyti pagalbinio ūkio paskirties pastatus, jų dalis, inžinerinius statinius pateikimo dienos raštu nepareiškia pageidavimo juos įsigyti pagal šį įstatymą, jie gali būti parduodami pagal Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymą.
4. Asmenys ir šeimos, įsigiję savivaldybės būstą ir pagalbinio ūkio paskirties pastatus šiame straipsnyje numatytais atvejais, parama būstui įsigyti ar išsinuomoti gali pasinaudoti tik praėjus 5 metams nuo savivaldybės būsto ir pagalbinio ūkio paskirties pastatų nuosavybės teisės perėjimo dienos, išskyrus asmenis ir šeimas, netekusius nusipirkto savivaldybės būsto ir pagalbinio ūkio paskirties pastatų dėl gaisrų, potvynių, stiprių vėjų ar kitų nuo žmogaus valios nepriklausančių aplinkybių.
5. Savivaldybės taryba tvirtina parduodamų savivaldybės būstų ir pagalbinio ūkio paskirties pastatų sąrašą, kurį skelbia savivaldybės interneto svetainėje.

### c77cf1c5c266
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

### 4baca9bf6662
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas
Citing article, whole:
24 straipsnis. Įmonės likvidavimas
1. Įmonė gali būti likviduojama Civilinio kodekso nustatytais juridinių asmenų likvidavimo pagrindais.
2. Įmonės savininko teises ir pareigas įgyvendinanti institucija priimti sprendimą likviduoti įmonę gali tik po to, kai yra Vyriausybės nutarimas nutraukti valstybės įmonės veiklą arba savivaldybės tarybos sprendimas nutraukti savivaldybės įmonės veiklą.
3. Sprendimą likviduoti įmonę priėmusi įmonės savininko teises ir pareigas įgyvendinanti institucija arba teismas privalo paskirti likvidatorių. Nuo likvidatoriaus paskyrimo įmonės valdymo organai netenka savo įgaliojimų.
4. Jeigu įmonė įsteigta ribotam laikui, likus ne mažiau kaip 3 mėnesiams iki nustatyto laikotarpio pabaigos, įmonės savininko teises ir pareigas įgyvendinanti institucija privalo paskirti likvidatorių arba priimti sprendimą pratęsti veiklos laikotarpį ir pakeisti įmonės įstatus. Jeigu šio Įstatymo 5 straipsnio 3 dalyje nurodytame teisės akte yra nustatytas laikotarpis, kuriam steigiama įmonė, sprendimas pratęsti šį valstybės įmonės veiklos laikotarpį gali būti priimamas gavus išankstinį Vyriausybės sutikimą, savivaldybės įmonės – gavus išankstinį savivaldybės tarybos sutikimą.
5. Jeigu įmonės savininko teises ir pareigas įgyvendinanti institucija nepriima sprendimo pratęsti įmonės veiklos laikotarpį ir nepaskiria likvidatoriaus, įmonės vadovas ar juridinių asmenų registro tvarkytojas turi teisę kreiptis į teismą, kad šis paskirtų likvidatorių.
>>> 6. Jeigu įmonės likvidavimo pagrindas yra teismo ar kreditorių susirinkimo sprendimas likviduoti bankrutavusią įmonę, ji likviduojama Įmonių bankroto įstatymo nustatyta tvarka.
7. Jeigu įmonės likvidavimo pagrindas yra juridinių asmenų registro tvarkytojo sprendimas, įmonė likviduojama taikant Civilinio kodekso nuostatas, reglamentuojančias juridinio asmens likvidavimą juridinių asmenų registro tvarkytojo iniciatyva.
8. Apie sprendimą likviduoti įmonę turi būti viešai paskelbta šio Įstatymo 3 straipsnio 9 dalyje nurodytame leidinyje tris kartus ne mažesniais kaip 30 dienų intervalais arba viešai paskelbta vieną kartą šio Įstatymo 3 straipsnio 9 dalyje nurodytame leidinyje ir pranešta visiems kreditoriams raštu. Skelbime arba pranešime turi būti nurodyta:
1) įmonės pavadinimas;
2) įmonės buveinė;
3) įmonės kodas;
4) registras, kuriame kaupiami ir saugomi duomenys apie likviduojamą įmonę;
5) sprendimo likviduoti įmonę priėmimo diena.
9. Apie likvidavimą pranešama juridinių asmenų registrui teisės aktų nustatyta tvarka ne vėliau kaip pirmą viešo paskelbimo dieną. Nuo sprendimo likviduoti įmonę priėmimo įmonė įgyja likviduojamos įmonės statusą, o jo netenka įmonę likvidavus ar įstatymų nustatytais atvejais atšaukus sprendimą ją likviduoti. Likvidavimo atšaukimą patvirtinantis dokumentas turi būti pateiktas juridinių asmenų registrui.
10. Likviduojamos įmonės kreditorių reikalavimai tenkinami įstatymų nustatyta tvarka. Patenkinus visus likviduojamos valstybės įmonės kreditorių reikalavimus, likęs turtas perduodamas valstybės įmonės savininko teises ir pareigas įgyvendinančiai institucijai, jeigu Vyriausybė nenutaria kitaip. Patenkinus visus likviduojamos savivaldybės įmonės kreditorių reikalavimus, likęs turtas savivaldybės tarybos sprendimu perduodamas kitiems savivaldybės administravimo subjektams.

### ddb5326a067f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas
Citing article, whole:
>>> 30 straipsnis. Neteko galios nuo 2022-01-01
¶1 Straipsnio naikinimas:

### 542fb7d1039a
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 30 str. tekstas redakcijoje nuo 2022-01-01 skiriasi nuo ankstesnės (2021-12-29), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2021-12-29: Pagrindinės informacijos investuotojams dokumentas 1. Pagrindinės informacijos investuotojams dokumente turi būti aiškiai nurodyti žodžiai „pagrindinė informacija investuotojams“ ir pateikiama visa investuotojams reikalinga informacija apie esmines kolektyvinio investavimo subjekto savybes, kurios pagrindu jie galėtų suprasti jiems siūlomo kolektyvinio investavimo subjekto esmę bei jam būdingą riziką ir galėtų priimti pagrįstus investicinius sprendimus. 2. Siekiant, kad informaciją būtų galima palyginti, pagrindinės informacijos investuotojams dokumentas turi būti parengtas laikantis Europos K
Edition from 2022-01-01: Neteko galios nuo 2022-01-01

---

## Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas
Citing article, whole:
5 straipsnis. Deklaracijos pateikimas
1. Deklaruojantys asmenys privalo pateikti deklaraciją VTEK nustatyta tvarka elektroninėmis priemonėmis, išskyrus šiame straipsnyje numatytas išimtis.
2. Deklaracijos pateikiamos nedelsiant, bet ne vėliau kaip per 30 kalendorinių dienų, po deklaruojančio asmens išrinkimo, priėmimo ar paskyrimo į pareigas dienos arba po deklaruojančio asmens statuso įgijimo dienos.
3. Asmenys, pretenduojantys dirbti valstybinėje tarnyboje (išskyrus šio straipsnio 4 ir 5 dalyse nurodytus asmenis), kartu su pretendento dokumentais pateikia deklaraciją institucijos ar įstaigos, kurioje pretenduoja dirbti, reikalavimu. Pateikti deklaraciją gali būti reikalaujama, jei pareigoms, į kurias asmuo pretenduoja, priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.
>>> 4. Kandidatai į Seimo narius, Respublikos Prezidentus, Europos Parlamento narius, savivaldybių tarybų narius deklaraciją pateikia atitinkamai Lietuvos Respublikos Seimo rinkimų įstatymo, Lietuvos Respublikos Prezidento rinkimų įstatymo, Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymo, Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymo nustatytais atvejais per Privačių interesų registrą.
5. Asmenys, kurių duomenys įstatymų nustatyta tvarka yra įslaptinti ir (arba) kurie vykdo žvalgybą, kontržvalgybą arba kriminalinę žvalgybą, arba asmenys, pretenduojantys į šias pareigas, deklaraciją pateikia institucijos ar įstaigos, kurioje eina pareigas ar į kurią pretenduoja, vadovui ar jo įgaliotam asmeniui šios institucijos ar įstaigos nustatyta tvarka ir terminais.
6. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, ir perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai deklaraciją pateikia arba patikslina iki dalyvavimo pirkimų procedūrose pradžios, joje nurodydami savo pareigas, atliekamas pirkimų procedūrose, ir pagal šio įstatymo 6 straipsnio 1 ir 2 dalis deklaruotinus duomenis. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai, nepateikę deklaracijos, neturi teisės dalyvauti pirkimų procedūrose ir turi būti atšaukti iš atitinkamų pareigų.
7. Su deklaruojančio asmens pateiktomis VTEK saugomomis deklaracijomis ir Privačių interesų registre tvarkomais duomenimis turi teisę susipažinti Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, teisėsaugos, audito, kontrolės institucijos ir kiti asmenys, kurie pagal įstatymus turi teisę susipažinti su tokia informacija.

### 5e4f292265b0
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Prezidento rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Neapmokestinamosios pajamos
1. Neapmokestinamosios pajamos yra šios:
1) pašalpos, kurias, gyventojui mirus, asmuo, su kuriuo gyventojas buvo susijęs darbo santykiais arba jų esmę atitinkančiais santykiais, išmoka jo sutuoktiniui arba vaika […]
2) pašalpos, mokamos iš valstybės ir savivaldybių biudžetų, taip pat Valstybinio socialinio draudimo fondo administravimo įstaigų mokamos nepensinės išmokos, išskyrus lig […]
3) pelno nesiekiančių vienetų pašalpos savo nariams, išmokėtos iš lėšų, sukauptų iš nario mokesčio, išskyrus pašalpas, kurias gauna gyventojai, susiję su šiais vienetais  […]
4) pašalpos stichinių nelaimių atvejais, jeigu jos išmokamos remiantis valstybės arba savivaldybių institucijų sprendimais;
5) Lietuvos Respublikos įstatymuose arba kituose teisės aktuose nustatyto dydžio kompensacijos, įskaitant teisės aktuose nustatytas tiesiogines išmokas pajamų lygiui pala […]
6) kompensacijos, mokamos už žalą ar nuostolius, patirtus dėl karo veiksmų arba buvusio politinio persekiojimo;
7) ne gyvybės draudimo išmokos išlaidoms, nuostoliams ar žalai visiškai ar iš dalies kompensuoti, taip pat nutraukus ne gyvybės draudimo sutartį gyventojui grąžinamos dra […]
8) išmokos pagal gyvybės draudimo sutartis, kurių terminas ne trumpesnis kaip 10 metų ir kurios sudarytos iki 2003 m. sausio 1 d., taip pat nutraukus tokias gyvybės draud […]
9) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmoka pagal gyvybės draudimo sutartį, kuri sudaryta nuo 2003 m. sausio 1 d. iki 2012 m. gruodž […]
9^1) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmoka pagal gyvybės draudimo sutartį, kuri sudaryta nuo 2013 m. sausio 1 d. ir kurioje numat […]
10) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmoka pagal gyvybės draudimo sutartį, sudarytą nuo 2003 m. sausio 1 d., kurioje numatyta, kad […]
11) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmokų dalis, viršijanti gyvybės draudimo įmokas, sumokėtas pagal gyvybės draudimo sutartį, su […]
12) pasibaigus gyvybės draudimo sutarties, sudarytos nuo 2003 m. sausio 1 d., galiojimo terminui gautos gyvybės draudimo išmokos dalis, lygi pagal šią sutartį sumokėtoms  […]
13) išmokos pagal gyvybės draudimo sutartis, mokamos apdraustojo mirties, sveikatos sužalojimo ar ligos atveju;
14) darbuotojo naudai darbdavio mokamų gyvybės draudimo įmokų pagal gyvybės draudimo sutartį, sudarytą iki 2012 m. gruodžio 31 d., kai draudimo sutarties terminas ne trum […]
14^1) darbuotojo naudai darbdavio mokamų gyvybės draudimo įmokų pagal gyvybės draudimo sutartį, sudarytą nuo 2013 m. sausio 1 d., kai draudimo sutarties terminas ne trump […]
15) gyventojo naudai kitų gyventojų mokamos gyvybės draudimo įmokos pagal gyvybės draudimo sutartis ir pensijų įmokos į pensijų sąskaitą pensijų fonde;
16) pagal iki 2012 m. gruodžio 31 d. sudarytą pensijų kaupimo sutartį iš pensijų fondo gauta pensijų išmoka, jeigu pensijų kaupimo sutarties terminas yra ne trumpesnis ka […]
16^1) iš pensijų fondo gauta pensijų išmoka, jeigu pagal nuo 2013 m. sausio 1 d. sudarytą pensijų kaupimo sutartį šios sutarties terminas yra ne trumpesnis kaip 5 metai i […]
17) pensijos ir rentos, gautos iš Lietuvos Respublikos valstybės, savivaldybių ir Valstybinio socialinio draudimo fondo biudžetų, taip pat iš tarptautinių organizacijų ir […]
18) iš gyvybės draudimą vykdančios draudimo įmonės ar kito pensijų anuitetų mokėjimą reglamentuojančiuose įstatymuose nustatyto pensijų anuitetų mokėtojo gauti pensijų an […]
19) neteko galios nuo 2013-07-13;
20) palūkanų už ne nuosavybės vertybinius popierius (išskyrus asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, išleistus ne nuosavybė […]
20^1) palūkanos už ne nuosavybės vertybinius popierius (išskyrus asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, išleistus ne nuosav […]
20^2) palūkanų už vartojimo kreditą, suteiktą per tarpusavio skolinimo platformą Lietuvos Respublikos vartojimo kredito įstatyme ar atitinkamame Europos ekonominės erdvės […]
21) palūkanos už Europos ekonominės erdvės valstybių vyriausybių, taip pat Europos ekonominės erdvės valstybių politinių ar teritorijos administracinių padalinių vertybin […]
22) Europos ekonominės erdvės valstybėse gautos palūkanos už jų bankuose ir kitose kredito įstaigose laikomus indėlius, sutartys dėl kurių sudarytos iki 2013 m. gruodžio  […]
23) pajamos iš žemės ūkio veiklos, jeigu šias pajamas gaunantis gyventojas mokestiniu laikotarpiu neprivalo registruotis ir nėra įregistruotas pridėtinės vertės mokesčio  […]
24) gyventojų pajamos už parduodamas pačių surinktas miško gėrybes (grybus, uogas, riešutus, vaistažoles), neviršijančios 3 000 eurų per mokestinį laikotarpį;
25) pajamos, gautos kaip labdara arba parama Lietuvos Respublikos labdaros ir paramos įstatymo (toliau – Labdaros ir paramos įstatymas) nustatyta tvarka;
26) paveldėjimo būdu gautos pajamos, kurios yra mokesčio objektas pagal Lietuvos Respublikos paveldimo turto mokestį reglamentuojančius teisės aktus; dovanojimo būdu gaut […]
27) ne individualios veiklos turto pardavimo ar kitokio perleidimo nuosavybėn pajamų, gautų pardavus ar kitaip perleidus nuosavybėn šios dalies 28, 30, 53 ir 54 punktuose […]
28) ne individualios veiklos turto pardavimo ar kitokio perleidimo nuosavybėn pajamos, gautos pardavus ar kitaip perleidus nuosavybėn kilnojamąjį daiktą (įskaitant kilnoj […]
29) neteko galios nuo 2013-07-13;
30) pajamų iš finansinių priemonių pardavimo ar kitokio perleidimo nuosavybėn ar išvestinių finansinių priemonių realizavimo, išskyrus tikslinėse teritorijose įsteigtų vi […]
31) sumos turtinei žalai, išskyrus negautas pajamas, atlyginti, teismų priteistos sumos neturtinei žalai atlyginti, taip pat išlaidų, susijusių su socialine, medicinine i […]
32) teismo priteistas arba pagal sutartį gautas išlaikymas;
33) mokyklų studentų ir mokinių stipendijos ir pašalpos, kurioms mokėti naudojamos Lietuvos Respublikos valstybės biudžeto ir savivaldybių biudžetų lėšos; vienetų (išskyr […]
34) mokyklų studentų ir mokinių stipendijos, kurioms mokėti naudojamos Lietuvos Respublikos ir užsienio valstybių įstatymų nustatyta tvarka įsteigtų pelno nesiekiančių vi […]
35) valstybės stipendija ir savivaldybių stipendijos;
36) premijos, skirtos konkurso tvarka iš Lietuvos Respublikos valstybės ar savivaldybių biudžetų, iš užsienio valstybės, jos politinio ar teritorijos administracinio pada […]
TAR pastaba. Įstatymo 17 straipsnio 36 p. nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ar vėlesnių mokestinių laikotarpių pajamas.
37) aukšto meistriškumo sporto varžybų prizas, jeigu šį prizą įsteigia ir skiria olimpiniam, paralimpiniam, regos, klausos, judėjimo ar intelekto negalią turinčių asmenų  […]
TAR pastaba. Įstatymo 17 straipsnio 37 p. nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ar vėlesnių mokestinių laikotarpių pajamas.
38) loterijų laimėjimai, jeigu juos išmoka Europos ekonominės erdvės valstybių vienetai, kurie šių valstybių teisės aktų nustatyta tvarka moka mokestį nuo loterijų apyvar […]
39) iš asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, per mokestinį laikotarpį gautų prizų ir dovanų vertė, neviršijanti 200 eurų,  […]
40) šios dalies 37 ir 38 punktuose nenurodyti 200 eurų vertės neviršijantys aukšto meistriškumo sporto varžybų, sporto renginių ir kiti prizai ir laimėjimai, jeigu jie iš […]
TAR pastaba. Įstatymo 17 straipsnio 40 p. nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ar vėlesnių mokestinių laikotarpių pajamas.
41) Lietuvos Respublikos teisės aktų nustatyta tvarka politinės kampanijos metu gautos ir šiai kampanijai panaudotos aukos ir dovanos;
42) religinių bendruomenių, bendrijų ir centrų (aukštesniųjų valdymo institucijų) dvasininkų, religinių apeigų patarnautojų ir aptarnaujančio personalo (išskyrus asmenis, […]
43) pavėluoto mokėjimo palūkanos, numatytos atsiskaitymą už žemės ūkio produkciją reglamentuojančiuose Lietuvos Respublikos teisės aktuose;
44) (neteko galios nuo 2009-08-04);
45) jūrininkų už darbą laivo, įregistruoto Europos ekonominės erdvės valstybės jūrų laivų registre, reiso metu gautos pajamos, kaip jos apibrėžtos šio Įstatymo 14 straips […]
46) iš pensijų kaupimo bendrovės gauta pensijų išmoka ar išmoka iš pensijų fondo dalyvio vardu pensijų fonde sukaupto pensijų turto pagal Pensijų kaupimo įstatymą arba ki […]
>>> 46^1) pajamos, gautos iš pensijų kaupimo bendrovės pagal Lietuvos Respublikos pensijų kaupimo įstatymo Nr. IX-1691 [[1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 straipsnių]], V skyriaus pavadinimo pakeitimo, Įstatymo papildymo 29^1 straipsniu ir 6 straipsnio bei Įstatymo priedo pripažinimo netekusiais galios įstatymo 32 straipsnio 3 dalį;
47) iš Europos Bendrijų lėšų gautos su darbo santykiais ar jų esmę atitinkančiais santykiais susijusios pajamos, kurios buvo apmokestintos mokesčiu Europos Bendrijų nauda […]
48) asmenų, Lietuvos Respublikoje išrinktų ar Lietuvos Respublikos valstybės institucijų sprendimu komandiruotų, perkeltų ar kitaip išsiųstų į tarptautines tarpvyriausybi […]
49) įstatymų nustatyto dydžio delspinigiai už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą;
50) vieneto likvidavimo atveju vieneto dalyvio (gyventojo) turtas (pinigai), kurio šaltinis yra kompensacijos, gautos pagal Europos Sąjungos finansinės paramos Lietuvos R […]
51) pajamas iš žemės ūkio veiklos gaunančių gyventojų gaunamos išmokos, mokamos kooperatinės bendrovės (kooperatyvo) dalyviams (nariams) skirstant šios (šio) kooperatinės […]
52) premijos, kurias inicijuoja pelno nesiekiančios organizacijos, veikiančios Labdaros ir paramos įstatyme nurodytais visuomenei naudingais tikslais, ir kurios yra skiri […]
53) pajamos, gautos pardavus ar kitaip perleidus nuosavybėn Europos ekonominės erdvės valstybėje esantį gyvenamąjį būstą (įskaitant priskirtą žemę), jeigu jame pastaruosi […]
54) pardavus ar kitaip perleidus nuosavybėn Europos ekonominės erdvės valstybėje esantį gyvenamąjį būstą (įskaitant priskirtą žemę), kuriame gyventojo gyvenamoji vieta, d […]
55) 1/4 metinio neapmokestinamojo pajamų dydžio, nurodyto šio įstatymo 20 straipsnio 1 dalies 1 punkte, per mokestinį laikotarpį neviršijančios pajamos, gautos kaip atlyg […]
56) pajamos, gautos už suteiktą pagalbą slaptai bendradarbiaujant su kriminalinės žvalgybos subjektais ar žvalgybos institucijomis;
57) atlyginimas už kompetentingai institucijai Lietuvos Respublikos pranešėjų apsaugos įstatymo nustatyta tvarka pateiktą vertingą informaciją apie pažeidimą;
58) darbuotojo pagal pasirinkimo sandorius iš darbdavio ar su juo susijusio asmens nauda, gauta įsigijus akcijų neatlygintinai ar už lengvatinę kainą, jeigu akcijos įsigy […]
TAR pastaba. 58 punkto nuostatos taikomos pajamoms pagal pasirinkimo sandorius, kurie sudaryti nuo 2020 m. vasario 1 d.
59) pagal tarptautinę teisę specialų statusą turinčio subjekto ar kito subjekto, su kuriuo Lietuvos Respublikos tarptautinis bendradarbiavimas atitinka Lietuvos Respublik […]
TAR pastaba. 17 straipsnio 1 dalies 59 punkto nuostatos taikomos nuo 2022-07-01.
60) atlyginimas už visuomenės poreikiams paimamą žemę ir (ar) kitą turtą, įskaitant visas Lietuvos Respublikos įstatymuose numatytas atlygintinas sumas, susijusias su šio […]
TAR pastaba. 60 punkto nuostatos taikomos pajamoms, gautoms 2026 m. gegužės 1 d. ar vėliau.
61) atlyginimas už valstybei parduodamą žemę ir (ar) kitą turtą, įskaitant Lietuvos Respublikos įstatymuose numatytas visas atlygintinas sumas, susijusias su šio turto pa […]
TAR pastaba. 61 punkto nuostatos taikomos pajamoms, gautoms 2026 m. gegužės 1 d. ar vėliau
2. Šio straipsnio 1 dalies 7, 8, 9, 9^1, 10, 11, 12, 13, 14, 14^1, 15, 16, 16^1, 17, 18, 20, 20^1, 20^2, 23, 24, 27, 28, 30, 32, 33, 34, 36, 39, 40, 42, 46 ir 53 punktuos […]
3. Šio straipsnio 1 dalies 14 punkto lengvata taikoma, kai įmokos mokamos pagal iki 2004 m. balandžio 30 d. sudarytas sutartis, kai įmokų gavėjas nėra tikslinėse teritori […]
4. Šio straipsnio 1 dalies 14^1 punkte nustatyta lengvata taikoma, kai įmokų gavėjas yra vienetas, įregistruotas ar kitaip organizuotas Europos ekonominės erdvės valstybė […]
5. Šio straipsnio 1 dalies 20 ir 20^2 punktuose nustatytos lengvatos nenuolatiniam Lietuvos gyventojui gali būti taikomos tik mokestiniam laikotarpiui pasibaigus, teikian […]
6. Šio straipsnio 1 dalies 9, 9^1 ir 10 punktuose nustatytos lengvatos taikomos, jeigu draudimo sutartyje numatytas naudos gavėjas nesikeitė nuo draudimo sutarties sudary […]
7. Šio straipsnio 1 dalies 20, 20^1, 20^2,^ 21 ir 30 punktų nuostatos netaikomos, jeigu šiuose punktuose nurodytos pajamos gaunamos per investicinę sąskaitą.

Cited law (Lietuvos Respublikos pensijų kaupimo įstatymas), 6 straipsnis today:
6 straipsnis. Neteko galios nuo 2026-01-01
¶1 Straipsnio naikinimas:

### e6e0e619fb91
Tool says: the cited place of another law has been repealed.
Details: „1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 straipsnių“ → Lietuvos Respublikos pensijų kaupimo įstatymas 6
Reference: „1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 straipsnių“ at 17 str. 1 d. 46^1 p.

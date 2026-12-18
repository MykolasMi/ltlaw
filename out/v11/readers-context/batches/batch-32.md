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

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Atsinaujinančių energijos išteklių naudojimas elektros energijos gamybai jūrinėje teritorijoje ir šių išteklių naudojimo skatinimas
1. Vyriausybės įgaliota institucija, atsižvelgdama į šio įstatymo 5 straipsnio 2 dalies 17 punkte nurodytą tvarkos aprašą, atlieka jūrinės teritorijos tyrimus ir kitus ve […]
1) organizuoja specialiojo teritorijų planavimo dokumento parengimą;
2) organizuoja specialiojo teritorijų planavimo dokumento strateginį pasekmių aplinkai vertinimą;
3) organizuoja planuojamos ūkinės veiklos poveikio aplinkai vertinimą;
4) organizuoja kitų veiksmų, būtinų elektros energijos gamybos iš atsinaujinančių išteklių leistinumui ir galimybėms įvertinti, atlikimą.
2. Elektros tinklų galia ir pralaidumai rezervuojami 1,4 GW leistinos generuoti galios atsinaujinančius išteklius naudojančioms elektrinėms, numatomoms plėtoti jūrinėje t […]
3. Vyriausybės įgaliota institucija organizuoja atsinaujinančius išteklius naudojančių elektrinių, numatytų Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorij […]
4. Jūrinės teritorijos dalis (dalys) atsinaujinančius energijos išteklius naudojančių elektrinių plėtrai ir eksploatacijai naudojama (naudojamos) tik turint Valstybinės e […]
5. Leidimus plėtrai ir eksploatacijai Valstybinė energetikos reguliavimo taryba išduoda konkurso būdu. Valstybinė energetikos reguliavimo taryba patikslina leidimą plėtra […]
6. Vyriausybės nutarimai dėl elektrinių plėtros jūrinėje teritorijoje rengiami kiekvienai jūrinės teritorijos daliai, kurioje tikslinga organizuoti konkursą (konkursus) a […]
7. Elektros energijos gamyba atsinaujinančius energijos išteklius naudojančiose elektrinėse jūrinės teritorijos dalyje (dalyse), vykdoma Vyriausybės ar jos įgaliotos inst […]
8. Elektrinių jūrinės teritorijos dalyje (dalyse) statyba ir elektros energijos gamyba gali būti vykdoma bendrai su kitomis valstybėmis narėmis, kaip tai numatyta šio įst […]
9. Konkursas naudoti jūrinę teritoriją Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorijoje nustatytose dalyse, plėtojant ne didesnės, negu šiame nutarime nu […]
10. Konkursas laikomas neįvykusiu ir naują konkurso paskelbimo datą nustato Vyriausybė, kai:
1) dalyvauti konkurse užsiregistruoja mažiau negu du dalyviai;
2) į konkurso dalyvių sąrašą įrašyti mažiau negu du konkurso dalyviai;
3) į potencialių konkurso laimėtojų sąrašą neįrašomas nė vienas konkurso dalyvis;
4) potencialiu konkurso laimėtoju laikomas konkurso dalyvis, vadovaujantis Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymu, nustatomas kaip neatitinka […]
11. Konkurse turi teisę dalyvauti Lietuvos Respublikos ir užsienio fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai, ar jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės, atitinkantys šias sąlygas:
1) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad:
a) konkurso dalyvis atitinka europinės ir transatlantinės integracijos kriterijus, numatytus Lietuvos Respublikos Konstitucijos 47 straipsnio 3 dalies įgyvendinimo konsti […]
b) nuosavybės teise įsigiję konkurso dalyvio akcijų, teisių, pajų ar kapitalo dalių (toliau – akcijos) fiziniai ar juridiniai asmenys arba kiti ūkio subjektai (toliau – t […]
c) asmenys, kurie nėra konkurso dalyvio tiesioginiai akcininkai, netiesioginiai akcininkai ir (ar) galutiniai naudos gavėjai ir kuriems yra perleistos balsavimo teisės ši […]
d) kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės asmuo atitinka šio punkto a, b ir c papunkčių nuostatas;
2) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad, konkurso dalyvį pripažinus konkurso laimėtoju, laimėtojas, įgyvendindamas elektrinių plėtros jūr […]
3) Valstybinei energetikos reguliavimo tarybai pateikę Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytus dokumentus, patvirtinančius dalyvio atitiktį Vyr […]
4) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad įsipareigoja prisiimti atsakomybę už prisijungimą prie elektros perdavimo tinklų sausumos teritor […]
5) pasirašę Elektros energetikos įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą ir pateikę Elektros energetikos įstatymo 21^1 straipsnio 1 dalyje nurodytą as […]
6) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad statys naujas elektrines ar įrengs anksčiau neeksploatuotas elektrines, kurių statybai ar įrengim […]
7) Valstybinei energetikos reguliavimo tarybai sumokėję konkurso dalyvio mokestį, kuris Valstybinės energetikos reguliavimo tarybos nustatomas įvertinus konkurso organiza […]
8) įrenginiams įsigyti nėra pasinaudoję šio įstatymo 20 straipsnio 24 dalyje nurodytais paramos šaltiniais. Ši nuostata netaikoma asmenims, dalyvaujantiems šio įstatymo 2 […]
9) nėra iškelta bankroto byla arba kreditoriai nevykdo bankroto procedūrų ne teismo tvarka;
10) nėra iškelta restruktūrizavimo byla;
11) nėra priimtas teismo, kreditorių ar juridinio asmens dalyvių sprendimas likviduoti juridinį asmenį;
12) yra vykdomi įsipareigojimai, susiję su mokesčių mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su mokesčių mokėjimu, jeigu jo neįvykdytų įsipareigoj […]
13) yra įvykdyti įsipareigojimai, susiję su viešuosius interesus atitinkančių paslaugų lėšų mokėjimu, arba suderintas šių įsipareigojimų įvykdymo grafikas;
14) yra vykdomi įsipareigojimai, susiję su socialinio draudimo įmokų mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su socialinio draudimo įmokų mokėjim […]
15) per pastaruosius 5 metus nėra įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikalstamas veikas nuosavybei, turtinėms teisėms ir turtiniams interesams, intelektin […]
16) juridinio asmens vadovas ar valdymo organo narys (nariai), ūkinės bendrijos tikrasis narys (nariai) ar fizinis asmuo neturi neišnykusio ar nepanaikinto teistumo arba  […]
>>> 17) pateikę informaciją apie pagrindinius planuojamo įgyvendinti elektrinių plėtros jūrinėje bei susijusios infrastruktūros statybos jūrinėje ir sausumos teritorijose projekto etapus, planuojamus statybų ir kitų susijusių darbų įgyvendinimo tvarkaraščius, kuriuose įtvirtinti terminai negali būti ilgesni negu šio straipsnio [[29 dalyje]], kai konkursas organizuojamas vadovaujantis šiuo straipsniu, ar 22^1 straipsnio 9 dalyje, kai konkursas organizuojamas vadovaujantis šio įstatymo 22^1 straipsniu, nustatyti terminai, planuojamus finansavimo šaltinius bei kitą Vyriausybės nustatytą su elektrinių plėtros jūrinėje teritorijoje projektu susijusią informaciją bei įsipareigojimą laiku ir tinkamai laikytis pateiktų elektrinių plėtros jūrinėje bei susijusios infrastruktūros statybos jūrinėje ir sausumos teritorijose projekto įgyvendinimo terminų bei kitų teisės aktuose nustatytų įsipareigojimų;
18) pateikę Valstybinei energetikos reguliavimo tarybai patvirtinimą, kad, laimėję konkursą, įsipareigoja per ne ilgesnį kaip 3 mėnesių laikotarpį, kai konkurso laimėtoja […]
12. Šio straipsnio 11 dalies 3 punkte nurodyti ūkio subjektai, kurių finansiniais pajėgumais remiasi konkurso dalyvis, prisiima solidariąją atsakomybę už elektrinių plėtr […]
13. Vertinant tiesioginių akcininkų, netiesioginių akcininkų, galutinių naudos gavėjų ir trečiųjų asmenų akcijų ir balsavimo teisių procentinę išraišką, taikomi šie princ […]
1) netiesioginis akcininkas ir (ar) galutinis naudos gavėjas neatitinka europinės ir transatlantinės integracijos kriterijų, jo turima akcijų paketo dalis nustatoma pagal […]
2) du ar daugiau tiesioginių akcininkų, netiesioginių akcininkų ir (ar) galutinių naudos gavėjų neatitinka europinės ir transatlantinės integracijos kriterijų, o jų kiekv […]
3) tiesioginiams akcininkams, netiesioginiams akcininkams, galutiniams naudos gavėjams ir (ar) tretiesiems asmenims yra perleistos kitų tiesioginių akcininkų, netiesiogin […]
4) konkurso dalyvis, jo tiesioginiai akcininkai ir (ar) jo netiesioginiai akcininkai yra bendrovės, kurių vertybiniais popieriais prekiaujama reguliuojamoje rinkoje, vert […]
14. Šio straipsnio 11 dalies 1, 8–16 punktuose numatytus reikalavimus privalo atitikti kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės dalyvis.
15. Valstybinė energetikos reguliavimo taryba prieš vieną mėnesį iki didžiausios galimos sandorio kainos paskelbimo dienos parengia ir viešai skelbia informaciją, reikali […]
1) vidutinį metinį elektros energijos gamybos kiekį;
2) vidutines kintamąsias ir pastoviąsias veiklos sąnaudas;
3) vidutines santykines investicijas į elektrinių įrengimą ir jų prijungimą prie elektros tinklų, įskaitant transformatorių pastotės sausumos teritorijoje plėtros sąnauda […]
4) paramos taikymo laikotarpį;
5) diskonto normą;
6) elektrinės naudingo eksploatavimo laikotarpį.
15^1. Valstybinė energetikos reguliavimo taryba nuo konkurso laimėtojo patvirtinimo dienos iki kol konkurso laimėtojui bus išduotas leidimas gaminti elektros energiją, be […]
16. Elektros energijos gamyba skatinama 15 metų laikotarpiu elektros energija prekiaujant pagal atsinaujinančių išteklių elektros energijos pirkimo–pardavimo sutartis ir  […]
1) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra mažesnė už sandorio kainą, viešuosius interesus atitinkančių paslaugų lėšų admi […]
2) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra didesnė už sandorio kainą, gamintojas viešuosius interesus atitinkančių paslaug […]
3) šios dalies 1 ir 2 punktuose nurodytos lėšos už praėjusius kalendorinius metus mokamos iki einamųjų metų vasario 15 dienos už pagamintą ir į elektros tinklus patiektą  […]
17. Vyriausybės nustatyta tvarka gamintojui viešuosius interesus atitinkančių paslaugų lėšos nemokamos už laikotarpį, kurį kitos paros prekybos elektros energijos biržoje […]
17^1. Viešuosius interesus atitinkančių paslaugų administratorius, atsižvelgdamas į Valstybinės energetikos reguliavimo tarybos vadovaujantis šio straipsnio 15^1 dalimi p […]
17^2. Per 6 mėnesius nuo šio straipsnio 16 dalyje nurodyto skatinimo laikotarpio pabaigos Valstybinė energetikos reguliavimo taryba įvertina konkurso laimėtojui išmokėtą  […]
18. Konkurso dalyviai kartu su Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytais dokumentais privalo pateikti pasiūlymus dėl pageidaujamos sandorio kain […]
1) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra didesnė už nulį, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, pasiūlęs mažiausią […]
2) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra lygi nuliui, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, nurodęs didžiausią vys […]
19. Valstybinė energetikos reguliavimo taryba ne vėliau kaip per 5 darbo dienas nuo potencialaus konkurso laimėtojo nustatymo dienos inicijuoja jo patikrą dėl atitikties  […]
20. Konkurso laimėtojas įrengia, eksploatuoja, nuosavybės teise valdo infrastruktūrą, reikalingą atsinaujinančius išteklius naudojančioms elektrinėms prijungti prie elekt […]
21. Konkurso laimėtojas per 4 mėnesius nuo jo paskelbimo konkurso laimėtoju dienos privalo Valstybinei energetikos reguliavimo tarybai pateikti prašymą gauti leidimą plėt […]
22. Konkurso laimėtojo inžineriniams tinklams įrengti ir eksploatuoti reikalingais servitutais, suprojektuotais teritorijų planavimo dokumento (dokumentų), skirto (skirtų […]
23. Jeigu teritorijų planavimo dokumento (dokumentų), skirto (skirtų) atsinaujinančius energijos išteklius naudojančioms elektrinėms, planuojamoms plėtoti jūrinės teritor […]
24. Vyriausybės įgaliota institucija savo interneto svetainėje šio straipsnio 1 ir 3 dalyse numatytų veiksmų atlikimo išlaidas viešai paskelbia per 5 kalendorines dienas  […]
25. Atsiradus papildomų elektros energijos gamybos pajėgumų plėtros poreikiui, Vyriausybės įgaliota institucija įvertina jų įrengimo tikslingumą ir prireikus peržiūri ar  […]
>>> 26. Leidimai plėtrai ir eksploatacijai šio įstatymo nustatyta tvarka ir sąlygomis išduodami fiziniams asmenims arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims, kitų valstybių narių juridinių asmenų ar kitų organizacijų padaliniams, įsteigtiems Lietuvos Respublikoje, kurie šio straipsnio [[19 dalyje]] nustatyta tvarka pripažinti konkurso laimėtojais ir kurie pateikia įsipareigojimą visą leidimo plėtrai ir eksploatacijai galiojimo laikotarpį atitikti europinės ir transatlantinės integracijos kriterijus, vadovaudamiesi šio straipsnio 11 dalies 1 punktu ir 13 dalyje nustatytais principais. Kai konkurso laimėtojas, siekdamas gauti leidimą plėtrai ir eksploatacijai, įsteigia juridinį asmenį ar kitos organizacijos padalinį Lietuvos Respublikoje, leidimas plėtrai ir eksploatacijai išduodamas konkurso laimėtojo Lietuvos Respublikoje įsteigtam juridiniam asmeniui, kitų valstybių narių juridinio asmens ar kitos organizacijos padaliniui. Šiuo atveju konkurso laimėtojas turi laiduoti Valstybinei energetikos reguliavimo tarybai jos nustatyta tvarka, kad jo įsteigtas juridinis asmuo ar kitos organizacijos padalinys vykdys šio straipsnio 11 dalyje nurodytas prievoles ir tinkamai įgyvendins šiame įstatyme nustatytus reikalavimus, taikomus atsinaujinančius išteklius naudojančių elektrinių plėtrai ir eksploatacijai jūrinėje teritorijoje. Konkurso laimėtojas, pateikęs laidavimą, tampa solidariai atsakingas už šio straipsnio 11 dalyje nurodytas prievoles ir tinkamą kitų šiame įstatyme nustatytų reikalavimų, susijusių su atsinaujinančius išteklius naudojančių elektrinių plėtra ir eksploatacija jūrinėje teritorijoje, kurie taikomi konkurso laimėtojo įsteigtam juridiniam asmeniui ar kitos organizacijos padaliniui, įgyvendinimą. Šiam juridiniam asmeniui ar kitos organizacijos padaliniui mutatis mutandis taikomos šioje dalyje ir šio straipsnio 11 dalyje nustatytos sąlygos.
27. Konkurso laimėtojo laidavimas, pateiktas pagal šio straipsnio 26 dalį, galioja tol, kol galioja išduotas leidimas plėtrai ir eksploatacijai. Panaikinus leidimą plėtra […]
28. Konkurso laimėtojo atitikties šio straipsnio 26 dalyje nurodytiems reikalavimams įvertinimo tvarka ir įspėjimo apie leidimo plėtrai ir eksploatacijai galiojimo sustab […]
29. Asmuo, gavęs leidimą plėtrai ir eksploatacijai, neturi teisės įgalioti kitų asmenų verstis šiame leidime nurodyta veikla arba perduoti jiems šios teisės pagal sutartį […]
1) per 4 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti statybą leidžiantį dokumentą, išskyrus atvejus, kai šį terminą įvykdyti vėluojama dėl valstybės,  […]
2) per 4 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos su perdavimo sistemos operatoriumi pasirašyti atsinaujinančius išteklius naudojančių elektrinių prijung […]
3) per 8 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti leidimą gaminti elektros energiją ketinimų protokole nurodytai elektrinės leistinai generuoti gal […]
4) nedidinti leidime plėtrai ir eksploatacijai numatytos leistinos generuoti galios, nemažinti leidime plėtrai ir eksploatacijai numatytos įrengtosios galios ir neplėsti  […]
5) laiku ir tinkamai vykdyti pagal šio straipsnio 11 dalies 2 ir 17 punktus prisiimtus įsipareigojimus;
6) veiklai, vykdomai pagal leidimą plėtrai ir eksploatacijai, naudoti Lietuvos Respublikos uostus tais atvejais, kai tai yra ekonomiškai pagrįsta ir kai uosto valdytojas  […]
7) Vyriausybės nustatyta tvarka ir terminais subjektui, nurodytam Energetikos įstatymo 13^1 straipsnyje, teikti ataskaitas apie elektrinių plėtros jūrinėje teritorijoje p […]
>>> 30. Už leidimų plėtrai ir eksploatacijai reguliuojamos veiklos sąlygų pažeidimus Valstybinė energetikos reguliavimo taryba įspėja šio leidimo turėtoją apie galimą leidimo galiojimo sustabdymą šio straipsnio 31 dalyje nustatytais pagrindais ir, šioje dalyje nustatytais terminais nepašalinus reguliuojamos veiklos pažeidimų, sustabdo jų galiojimą arba informuoja apie šio leidimo galiojimo panaikinimą šio straipsnio 33 dalyje nustatytais pagrindais. Leidimo plėtrai ir eksploatacijai turėtojui, kuris yra įspėtas apie leidimo galiojimo sustabdymą ar kurio leidimo galiojimas yra sustabdytas, nustatomas 30 kalendorinių dienų laikotarpis, per kurį turi būti pašalinti reguliuojamos veiklos pažeidimai. Pažeidimams pašalinti gali būti nustatomas ilgesnis laikotarpis, jeigu tai reikalinga dėl objektyvių priežasčių: dėl nuo leidimo turėtojo nepriklausančių priežasčių – valstybės, kitų asmenų veiksmų ar neveikimo arba nenugalimos jėgos aplinkybių, kitų aplinkybių, kurių leidimo turėtojas negalėjo kontroliuoti, protingai numatyti ir negalėjo užkirsti kelio šioms aplinkybėms ar jų pasekmėms atsirasti, ir kai nėra leidimo turėtojo kaltės, – leidimo turėtojas šio straipsnio [[29 dalyje]], kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar 22^1 straipsnio 9 dalyje, kai konkursas organizuotas vadovaujantis šio įstatymo 22^1 straipsniu, nustatytais terminais negauna statybą leidžiančio dokumento ar leidimo gaminti elektros energiją. Laikotarpis pažeidimams pašalinti negali būti ilgesnis kaip 90 kalendorinių dienų, išskyrus atvejus, kai pažeidimams, įvykusiems dėl valstybės, kitų asmenų veiksmų ar neveikimo arba nenugalimos jėgos aplinkybių, pašalinti reikalingas ilgesnis laikotarpis.
31. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba sustabdo, jeigu:
1) išdavus leidimą plėtrai ir eksploatacijai leidimo galiojimo laikotarpiu paaiškėja, kad konkursui pateiktuose dokumentuose pateikti netikslūs duomenys arba duomenys tur […]
2) leidimo plėtrai ir eksploatacijai turėtojas pažeidė šio straipsnio 29 dalies 3 ir 4 punktuose, kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar šio įstatym […]
3) leidimo plėtrai ir eksploatacijai turėtojas ilgiau negu vienus metus nevykdo įsipareigojimų, susijusių su mokesčių, įskaitant socialinio draudimo įmokas, taip pat, kai […]
4) leidimo plėtrai ir eksploatacijai turėtojas leidimo galiojimo laikotarpiu neatitinka šio straipsnio 26 dalyje nurodyto reikalavimo dėl atitikties europinės ir transatl […]
32. Kai leidimo plėtrai ir eksploatacijai turėtojas per Valstybinės energetikos reguliavimo tarybos nustatytą laikotarpį pateikia dokumentus, įrodančius, kad šio straipsn […]
33. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba panaikina, jeigu:
1) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas jau buvo sustabdytas, pakartotinai per 12 mėnesių nuo šio leidimo galiojimo sustabdymo dienos paž […]
2) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 31 dalies 1 punkte nurodytu pagrindu, per pažeidimams pašalinti nustat […]
3) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 31 dalies 2, 3 ar 4 punkte nurodytais pagrindais, per pažeidimams paša […]
4) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas, vykdo leidime nurodytą veiklą;
5) leidimą plėtrai ir eksploatacijai turintis juridinis asmuo pasibaigė jį likvidavus ar reorganizavus;
6) fizinis asmuo, turėjęs leidimą plėtrai ir eksploatacijai, miršta;
7) leidimo plėtrai ir eksploatacijai turėtojas Valstybinei energetikos reguliavimo tarybai pateikia prašymą panaikinti leidimo plėtrai ir eksploatacijai galiojimą.
34. Valstybinė energetikos reguliavimo taryba prižiūri, kaip laikomasi leidime plėtrai ir eksploatacijai nustatytų reguliuojamos veiklos sąlygų.
35. Šiame straipsnyje nurodyto konkurso dalyvis, pasiūlęs didesnį už nulį vystymo mokestį ir pagal šio straipsnio 19 dalį pripažintas konkurso laimėtoju, ne vėliau kaip p […]
36. Šio įstatymo 22^1 straipsnyje nurodyto konkurso dalyvis, pagal šio straipsnio 19 dalį pripažintas konkurso laimėtoju, per 60 kalendorinių dienų nuo paskelbimo konkurs […]
37. Kai perdavimo sistemos operatorius Elektros energetikos įstatymo 21^1 straipsnyje nustatyta tvarka ir sąlygomis pasinaudoja konkurso dalyvio pateiktu prievolių įvykdy […]
38. Leidimo plėtrai ir eksploatacijai turėtojas Vyriausybės nustatyta tvarka į atskirą valstybės iždo sąskaitą lėšas perveda šiais atvejais:
1) kai nesilaiko pagal šio straipsnio 11 dalies 2 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus į […]
2) kai nesilaiko šio straipsnio 29 dalies 1 ir (ar) 2 punktuose, kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar šio įstatymo 22^1 straipsnio 9 dalies 1 ir ( […]
3) kai nesilaiko šio straipsnio 29 dalies 7 punkte nustatytų veiklos sąlygų ir neteikia ataskaitų apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą […]
4) kai vykdant šio straipsnio 11 dalies 2 punkte nustatytus reikalavimus konkurso laimėtojas yra įpareigojamas pervesti lėšas į valstybės iždo sąskaitą.
39. Pagal šio straipsnio 35–38 dalis gautos lėšos yra kaupiamos atskiroje valstybės iždo sąskaitoje, kuri skelbiama Energetikos ministerijos interneto svetainėje, ir Vyri […]
40. Elektros energija, pagaminta iš atsinaujinančių išteklių, taip pat elektros energija, pagaminta elektrinėse jų technologinių bandymų metu, kai elektrinė yra prijungta […]
41. Teritorijų, reikalingų prijungti atsinaujinančius energijos išteklius naudojančias elektrines, planuojamas plėtoti jūrinės teritorijos dalyje (dalyse), prie elektros  […]

Cited place: in the same article, shown above.

OLDER EDITION (2023-12-05) of the cited article:
22 straipsnis. Atsinaujinančių energijos išteklių naudojimas elektros energijos gamybai jūrinėje teritorijoje ir šių išteklių naudojimo skatinimas
1. Vyriausybės įgaliota institucija, atsižvelgdama į šio įstatymo 5 straipsnio 2 dalies 17 punkte nurodytą tvarkos aprašą, atlieka jūrinės teritorijos tyrimus ir kitus ve […]
1) organizuoja specialiojo teritorijų planavimo dokumento parengimą;
2) organizuoja specialiojo teritorijų planavimo dokumento strateginį pasekmių aplinkai vertinimą;
3) organizuoja planuojamos ūkinės veiklos poveikio aplinkai vertinimą;
4) organizuoja kitų veiksmų, būtinų elektros energijos gamybos iš atsinaujinančių išteklių leistinumui ir galimybėms įvertinti, atlikimą.
2. Elektros tinklų galia ir pralaidumai rezervuojami 1,4 GW leistinos generuoti galios atsinaujinančius išteklius naudojančioms elektrinėms, numatomoms plėtoti jūrinėje t […]
3. Vyriausybės įgaliota institucija organizuoja atsinaujinančius išteklius naudojančių elektrinių, numatytų Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorij […]
4. Jūrinės teritorijos dalis (dalys) atsinaujinančius energijos išteklius naudojančių elektrinių plėtrai ir eksploatacijai naudojama (naudojamos) tik turint Valstybinės e […]
5. Leidimus plėtrai ir eksploatacijai Valstybinė energetikos reguliavimo taryba išduoda konkurso būdu.
6. Vyriausybės nutarimai dėl elektrinių plėtros jūrinėje teritorijoje rengiami kiekvienai jūrinės teritorijos daliai, kurioje tikslinga organizuoti konkursą (konkursus) a […]
7. Elektros energijos gamyba atsinaujinančius energijos išteklius naudojančiose elektrinėse jūrinės teritorijos dalyje (dalyse), vykdoma Vyriausybės ar jos įgaliotos inst […]
8. Elektrinių jūrinės teritorijos dalyje (dalyse) statyba ir elektros energijos gamyba gali būti vykdoma bendrai su kitomis valstybėmis narėmis, kaip tai numatyta šio įst […]
9. Konkursas naudoti jūrinę teritoriją Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorijoje nustatytose dalyse plėtojant ne didesnės negu šiame nutarime nust […]
10. Konkursas laikomas neįvykusiu ir naują konkurso paskelbimo datą nustato Vyriausybė, kai:
1) dalyvauti konkurse užsiregistruoja mažiau negu du dalyviai;
2) į konkurso dalyvių sąrašą įrašyti mažiau negu du konkurso dalyviai;
3) į potencialių konkurso laimėtojų sąrašą neįrašomas nė vienas konkurso dalyvis;
4) potencialiu konkurso laimėtoju laikomas konkurso dalyvis, vadovaujantis Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymu, nustatomas kaip neatitinka […]
11. Konkurse turi teisę dalyvauti Lietuvos Respublikos ir užsienio fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai, ar jungtinės veiklos  […]
1) Valstybinei energetikos reguliavimo tarybai pateikę dokumentus, įrodančius, kad:
a) konkurso dalyvis atitinka europinės ir transatlantinės integracijos kriterijus, numatytus Lietuvos Respublikos Konstitucijos 47 straipsnio 3 dalies įgyvendinimo konsti […]
b) nuosavybės teise įsigiję konkurso dalyvio akcijų, teisių, pajų ar kapitalo dalių (toliau – akcijos) fiziniai ar juridiniai asmenys arba kiti ūkio subjektai (toliau – t […]
c) asmenys, kurie nėra konkurso dalyvio tiesioginiai akcininkai, netiesioginiai akcininkai ir (ar) galutiniai naudos gavėjai ir kuriems yra perleistos balsavimo teisės ši […]
d) kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės asmuo atitinka šio punkto a, b ir c papunkčių nuostatas;
2) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad, konkurso dalyvį pripažinus konkurso laimėtoju, laimėtojas, įgyvendindamas elektrinių plėtros jūr […]
3) Valstybinei energetikos reguliavimo tarybai pateikę Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytus dokumentus, patvirtinančius dalyvio atitiktį Vyr […]
4) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad įsipareigoja prisiimti atsakomybę už prisijungimą prie elektros perdavimo tinklų sausumos teritor […]
5) pasirašę Elektros energetikos įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą ir pateikę Elektros energetikos įstatymo 21^1 straipsnio 1 dalyje nurodytą as […]
6) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad statys naujas elektrines ar įrengs anksčiau neeksploatuotas elektrines, kurių statybai ar įrengim […]
7) Valstybinei energetikos reguliavimo tarybai sumokėję konkurso dalyvio mokestį, kuris Valstybinės energetikos reguliavimo tarybos nustatomas įvertinus konkurso organiza […]
8) įrenginiams įsigyti nėra pasinaudoję šio įstatymo 20 straipsnio 24 dalyje nurodytais paramos šaltiniais. Ši nuostata netaikoma asmenims, dalyvaujantiems šio įstatymo 2 […]
9) nėra iškelta bankroto byla arba kreditoriai nevykdo bankroto procedūrų ne teismo tvarka;
10) nėra iškelta restruktūrizavimo byla;
11) nėra priimtas teismo, kreditorių ar juridinio asmens dalyvių sprendimas likviduoti juridinį asmenį;
12) yra vykdomi įsipareigojimai, susiję su mokesčių mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su mokesčių mokėjimu, jeigu jo neįvykdytų įsipareigoj […]
13) yra įvykdyti įsipareigojimai, susiję su viešuosius interesus atitinkančių paslaugų lėšų mokėjimu, arba suderintas šių įsipareigojimų įvykdymo grafikas;
14) yra vykdomi įsipareigojimai, susiję su socialinio draudimo įmokų mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su socialinio draudimo įmokų mokėjim […]
15) per pastaruosius 5 metus nėra įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikalstamas veikas nuosavybei, turtinėms teisėms ir turtiniams interesams, intelektin […]
16) juridinio asmens vadovas ar valdymo organo narys (nariai), ūkinės bendrijos tikrasis narys (nariai) ar fizinis asmuo neturi neišnykusio ar nepanaikinto teistumo arba  […]
17) pateikę informaciją apie pagrindinius planuojamo įgyvendinti elektrinių plėtros jūrinėje teritorijoje projekto etapus, planuojamus statybų ir kitų susijusių darbų įgy […]
18) pateikę Valstybinei energetikos reguliavimo tarybai patvirtinimą, kad, laimėję konkursą, įsipareigoja per ne ilgesnį kaip 3 mėnesių laikotarpį, kai konkurso laimėtoja […]
12. Vertinant tiesioginių akcininkų, netiesioginių akcininkų, galutinių naudos gavėjų ir trečiųjų asmenų akcijų ir balsavimo teisių procentinę išraišką, taikomi šie princ […]
1) netiesioginis akcininkas ir (ar) galutinis naudos gavėjas neatitinka europinės ir transatlantinės integracijos kriterijų, jo turima akcijų paketo dalis nustatoma pagal […]
2) du ar daugiau tiesioginių akcininkų, netiesioginių akcininkų ir (ar) galutinių naudos gavėjų neatitinka europinės ir transatlantinės integracijos kriterijų, o jų kiekv […]
3) tiesioginiams akcininkams, netiesioginiams akcininkams, galutiniams naudos gavėjams ir (ar) tretiesiems asmenims yra perleistos kitų tiesioginių akcininkų, netiesiogin […]
4) konkurso dalyvis, jo tiesioginiai akcininkai ir (ar) jo netiesioginiai akcininkai yra bendrovės, kurių vertybiniais popieriais prekiaujama reguliuojamoje rinkoje, vert […]
13. Šio straipsnio 11 dalies 1, 8–16 punktuose numatytus reikalavimus privalo atitikti kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės dalyvis.
14. Valstybinė energetikos reguliavimo taryba prieš vieną mėnesį iki didžiausios galimos sandorio kainos paskelbimo dienos parengia ir viešai skelbia informaciją, reikali […]
1) vidutinį metinį elektros energijos gamybos kiekį;
2) vidutines kintamąsias ir pastoviąsias veiklos sąnaudas;
3) vidutines santykines investicijas į elektrinių įrengimą ir jų prijungimą prie elektros tinklų, įskaitant transformatorių pastotės sausumos teritorijoje plėtros sąnauda […]
4) paramos taikymo laikotarpį;
5) diskonto normą;
6) elektrinės naudingo eksploatavimo laikotarpį.
15. Elektros energijos gamyba skatinama 15 metų laikotarpiu elektros energija prekiaujant pagal atsinaujinančių išteklių elektros energijos pirkimo–pardavimo sutartis ir  […]
1) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra mažesnė už sandorio kainą, viešuosius interesus atitinkančių paslaugų lėšų admi […]
2) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra didesnė už sandorio kainą, gamintojas viešuosius interesus atitinkančių paslaug […]
3) šios dalies 1 ir 2 punktuose nurodytos lėšos už praėjusius kalendorinius metus mokamos iki einamųjų metų vasario 15 dienos už pagamintą ir į elektros tinklus patiektą  […]
16. Vyriausybės nustatyta tvarka gamintojui viešuosius interesus atitinkančių paslaugų lėšos nemokamos už laikotarpį, kurį kitos paros prekybos elektros energijos biržoje […]
17. Konkurso dalyviai kartu su Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytais dokumentais privalo pateikti pasiūlymus dėl pageidaujamos sandorio kain […]
1) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra didesnė už nulį, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, pasiūlęs mažiausią […]
2) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra lygi nuliui, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, nurodęs didžiausią vys […]
18. Valstybinė energetikos reguliavimo taryba ne vėliau kaip per 5 darbo dienas nuo potencialaus konkurso laimėtojo nustatymo inicijuoja jo patikrą dėl atitikties naciona […]
19. Konkurso laimėtojas įrengia, eksploatuoja, nuosavybės teise valdo infrastruktūrą, reikalingą atsinaujinančius išteklius naudojančioms elektrinėms prijungti prie elekt […]
20. Konkurso laimėtojas, gavęs leidimą plėtrai ir eksploatacijai, įgyja teisę naudoti jūrinės teritorijos dalį (dalis), nustatytą (nustatytas) Vyriausybės nutarime dėl el […]
21. Vyriausybės įgaliota institucija savo interneto svetainėje šio straipsnio 1 dalyje numatytų veiksmų atlikimo išlaidas viešai paskelbia per 5 kalendorines dienas nuo š […]
22. Atsiradus papildomų elektros energijos gamybos pajėgumų plėtros poreikiui, Vyriausybės įgaliota institucija įvertina jų įrengimo tikslingumą ir prireikus peržiūri ar  […]
23. Leidimai plėtrai ir eksploatacijai šio įstatymo nustatyta tvarka ir sąlygomis išduodami fiziniams asmenims arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims […]
24. Konkurso laimėtojo atitikties šio straipsnio 23 dalyje nurodytiems reikalavimams įvertinimo tvarka ir įspėjimo apie leidimo plėtrai ir eksploatacijai galiojimo sustab […]
25. Asmuo, gavęs leidimą plėtrai ir eksploatacijai, neturi teisės įgalioti kitų asmenų verstis šiame leidime nurodyta veikla arba perduoti jiems šios teisės pagal sutartį […]
1) per 3 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti statybą leidžiantį dokumentą;
2) per 6 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti leidimą gaminti elektros energiją ketinimų protokole nurodytai elektrinės leistinai generuoti gal […]
3) nedidinti leidime plėtrai ir eksploatacijai numatytos leistinos generuoti galios, nemažinti leidime plėtrai ir eksploatacijai numatytos įrengtosios galios ir neplėsti  […]
4) laiku ir tinkamai vykdyti pagal šio straipsnio 11 dalies 2 ir 18 punktus prisiimtus įsipareigojimus;
5) Vyriausybės nustatyta tvarka ir terminais Lietuvos energetikos agentūrai teikti ataskaitas apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą ir  […]
26. Už leidimų plėtrai ir eksploatacijai reguliuojamos veiklos sąlygų pažeidimus Valstybinė energetikos reguliavimo taryba įspėja šio leidimo turėtoją apie galimą leidimo […]
27. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba sustabdo, jeigu:
1) išdavus leidimą plėtrai ir eksploatacijai leidimo galiojimo laikotarpiu paaiškėja, kad konkursui pateiktuose dokumentuose pateikti netikslūs duomenys arba duomenys tur […]
2) leidimo plėtrai ir eksploatacijai turėtojas pažeidė šio straipsnio 25 dalies 2 ir 3 punktuose nustatytas reguliuojamos veiklos sąlygas, išskyrus atvejus, kai pastatoma […]
3) leidimo plėtrai ir eksploatacijai turėtojas ilgiau negu vienus metus nevykdo įsipareigojimų, susijusių su mokesčių, įskaitant socialinio draudimo įmokas, taip pat, kai […]
4) leidimo plėtrai ir eksploatacijai turėtojas leidimo galiojimo laikotarpiu neatitinka šio straipsnio 23 dalyje nurodyto reikalavimo dėl atitikties europinės ir transatl […]
28. Kai leidimo plėtrai ir eksploatacijai turėtojas per Valstybinės energetikos reguliavimo tarybos nustatytą laikotarpį pateikia dokumentus, įrodančius, kad šio straipsn […]
29. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba panaikina, jeigu:
1) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas jau buvo sustabdytas, pakartotinai per 12 mėnesių nuo šio leidimo galiojimo sustabdymo dienos pažeidžia šio straipsnio 25 dalies 3 punkte nustatytas reguliuojamos veiklos sąlygas;
2) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 27 dalies 1 punkte nurodytu pagrindu, per pažeidimams pašalinti nustatytą laikotarpį nepateikia patikslintų duomenų, nepašalina netikslumų arba Valstybinė energetikos reguliavimo taryba nustato, kad pateikti duomenys neatitinka reikalavimų, galiojusių leidimo plėtrai ir eksploatacijai išdavimo dieną;
3) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 27 dalies 2, 3 ar 4 punkte nurodytais pagrindais, per pažeidimams pašalinti nustatytą laikotarpį jų nepašalino;
4) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas, vykdo leidime nurodytą veiklą;
5) leidimą plėtrai ir eksploatacijai turintis juridinis asmuo pasibaigė jį likvidavus ar reorganizavus;
6) fizinis asmuo, turėjęs leidimą plėtrai ir eksploatacijai, miršta;
7) leidimo plėtrai ir eksploatacijai turėtojas Valstybinei energetikos reguliavimo tarybai pateikia prašymą panaikinti leidimo plėtrai ir eksploatacijai galiojimą.
30. Valstybinė energetikos reguliavimo taryba prižiūri, kaip laikomasi leidime plėtrai ir eksploatacijai nustatytų reguliuojamos veiklos sąlygų.
31. Šiame straipsnyje nurodyto konkurso dalyvis, pagal šio straipsnio 18 dalį pripažintas konkurso laimėtoju, per 5 metus nuo leidimo gaminti elektros energiją gavimo die […]
32. Šio įstatymo 22^1 straipsnyje nurodyto konkurso dalyvis, pagal šio straipsnio 18 dalį pripažintas konkurso laimėtoju, per 60 kalendorinių dienų nuo paskelbimo konkurs […]
33. Kai perdavimo sistemos operatorius Elektros energetikos įstatymo 21^1 straipsnyje nustatyta tvarka ir sąlygomis pasinaudoja konkurso dalyvio pateiktu prievolių įvykdy […]
34. Leidimo plėtrai ir eksploatacijai turėtojas Vyriausybės nustatyta tvarka į atskirą valstybės iždo sąskaitą lėšas perveda šiais atvejais:
1) kai nesilaiko pagal šio straipsnio 11 dalies 2 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus į […]
2) kai nesilaiko pagal šio straipsnio 11 dalies 18 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus  […]
3) kai nesilaiko šio straipsnio 25 dalies 1 punkte nustatytų veiklos sąlygų ir per 3 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos nėra gavęs statybą leidžian […]
4) kai nesilaiko šio straipsnio 25 dalies 5 punkte nustatytų veiklos sąlygų ir neteikia ataskaitų apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą […]
5) kai vykdant šio straipsnio 11 dalies 2 punkte nustatytus reikalavimus konkurso laimėtojas yra įpareigojamas pervesti lėšas į valstybės iždo sąskaitą.
35. Pagal šio straipsnio 31–34 dalis gautos lėšos yra kaupiamos atskiroje valstybės iždo sąskaitoje, kuri skelbiama Energetikos ministerijos interneto svetainėje, ir Vyri […]
36. Elektros energija, pagaminta iš atsinaujinančių išteklių, taip pat elektros energija, pagaminta elektrinėse jų technologinių bandymų metu, kai elektrinė yra prijungta […]
37. Teritorijų, reikalingų prijungti atsinaujinančius energijos išteklius naudojančias elektrines, planuojamas plėtoti jūrinės teritorijos dalyje (dalyse), prie elektros  […]

OLDER EDITION (2023-12-05) of the citing provision (22 str. 11 d. 17 p.):
11. Konkurse turi teisę dalyvauti Lietuvos Respublikos ir užsienio fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai, ar jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės, atitinkantys šias sąlygas:
1) Valstybinei energetikos reguliavimo tarybai pateikę dokumentus, įrodančius, kad:
a) konkurso dalyvis atitinka europinės ir transatlantinės integracijos kriterijus, numatytus Lietuvos Respublikos Konstitucijos 47 straipsnio 3 dalies įgyvendinimo konstitucinio įstatymo 4 straipsnyje (toliau – europinės ir transatlantinės integracijos kriterijai);
b) nuosavybės teise įsigiję konkurso dalyvio akcijų, teisių, pajų ar kapitalo dalių (toliau – akcijos) fiziniai ar juridiniai asmenys arba kiti ūkio subjektai (toliau – tiesioginiai akcininkai), fiziniai ar juridiniai asmenys arba kiti ūkio subjektai, nuosavybės teise tiesiogiai neturintys konkurso dalyvio akcijų, bet galintys daryti įtaką konkurso dalyviui per savo turimas konkurso dalyvio tiesioginio akcininko akcijas ar kitų netiesioginių akcininkų (kai yra akcininkų eilė) akcijas (toliau – netiesioginiai akcininkai), ir fiziniai asmenys, kurie nuosavybės teise yra tiesiogiai arba netiesiogiai įsigiję konkurso dalyvio akcijų (toliau – galutiniai naudos gavėjai) atitinka europinės ir transatlantinės integracijos kriterijus, arba, nors ir neatitinka šių kriterijų, tačiau jų kiekvieno atskirai ar visų kartu turimų konkurso dalyvio akcijų ar balsavimo teisių dalių procentinė išraiška, vertinant pagal šio straipsnio 12 dalyje numatytus principus, nesudaro ir neviršija Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo 2 straipsnio 14 dalyje nurodyto dydžio (toliau – kvalifikuotoji akcijų paketo dalis);
c) asmenys, kurie nėra konkurso dalyvio tiesioginiai akcininkai, netiesioginiai akcininkai ir (ar) galutiniai naudos gavėjai ir kuriems yra perleistos balsavimo teisės šio straipsnio 12 dalies 3 punkte numatytais atvejais (toliau – tretieji asmenys), atitinka europinės ir transatlantinės integracijos kriterijus arba, nors ir neatitinka šių kriterijų, tačiau jų kiekvieno atskirai ar visų kartu turimų balsavimo teisių dalių procentinė išraiška, vertinant pagal šio straipsnio 12 dalyje numatytus principus, nesudaro ir neviršija kvalifikuotosios akcijų paketo dalies;
d) kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės asmuo atitinka šio punkto a, b ir c papunkčių nuostatas;
2) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad, konkurso dalyvį pripažinus konkurso laimėtoju, laimėtojas, įgyvendindamas elektrinių plėtros jūrinėje teritorijoje projektą, įsipareigoja laikytis Vyriausybės nustatytų reikalavimų, kurie susiję su šiltnamio efektą sukeliančių dujų išmetimo mažinimo tikslais, investicijomis į aplinkos apsaugą, parama, kurios dydis apskaičiuojamas dauginant praėjusiais kalendoriniais metais pagamintą ir į elektros tinklus patiektą elektros energijos kiekį iš 1 euro už 1 MWh ir kuri Vyriausybės nustatyta tvarka skiriama vietos bendruomenėms, taip pat kurie susiję su mažų ir vidutinių įmonių įtraukimu į projekto įgyvendinimą;
3) Valstybinei energetikos reguliavimo tarybai pateikę Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytus dokumentus, patvirtinančius dalyvio atitiktį Vyriausybės nustatytiems reikalavimams dėl finansinio pajėgumo ir turimos patirties įgyvendinant elektrinių plėtros jūrinėje teritorijoje projektus;
4) Valstybinei energetikos reguliavimo tarybai pat […]

OLDER EDITION (2023-12-05) of the cited article:
22 straipsnis. Atsinaujinančių energijos išteklių naudojimas elektros energijos gamybai jūrinėje teritorijoje ir šių išteklių naudojimo skatinimas
1. Vyriausybės įgaliota institucija, atsižvelgdama į šio įstatymo 5 straipsnio 2 dalies 17 punkte nurodytą tvarkos aprašą, atlieka jūrinės teritorijos tyrimus ir kitus ve […]
1) organizuoja specialiojo teritorijų planavimo dokumento parengimą;
2) organizuoja specialiojo teritorijų planavimo dokumento strateginį pasekmių aplinkai vertinimą;
3) organizuoja planuojamos ūkinės veiklos poveikio aplinkai vertinimą;
4) organizuoja kitų veiksmų, būtinų elektros energijos gamybos iš atsinaujinančių išteklių leistinumui ir galimybėms įvertinti, atlikimą.
2. Elektros tinklų galia ir pralaidumai rezervuojami 1,4 GW leistinos generuoti galios atsinaujinančius išteklius naudojančioms elektrinėms, numatomoms plėtoti jūrinėje t […]
3. Vyriausybės įgaliota institucija organizuoja atsinaujinančius išteklius naudojančių elektrinių, numatytų Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorij […]
4. Jūrinės teritorijos dalis (dalys) atsinaujinančius energijos išteklius naudojančių elektrinių plėtrai ir eksploatacijai naudojama (naudojamos) tik turint Valstybinės e […]
5. Leidimus plėtrai ir eksploatacijai Valstybinė energetikos reguliavimo taryba išduoda konkurso būdu.
6. Vyriausybės nutarimai dėl elektrinių plėtros jūrinėje teritorijoje rengiami kiekvienai jūrinės teritorijos daliai, kurioje tikslinga organizuoti konkursą (konkursus) a […]
7. Elektros energijos gamyba atsinaujinančius energijos išteklius naudojančiose elektrinėse jūrinės teritorijos dalyje (dalyse), vykdoma Vyriausybės ar jos įgaliotos inst […]
8. Elektrinių jūrinės teritorijos dalyje (dalyse) statyba ir elektros energijos gamyba gali būti vykdoma bendrai su kitomis valstybėmis narėmis, kaip tai numatyta šio įst […]
9. Konkursas naudoti jūrinę teritoriją Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorijoje nustatytose dalyse plėtojant ne didesnės negu šiame nutarime nust […]
10. Konkursas laikomas neįvykusiu ir naują konkurso paskelbimo datą nustato Vyriausybė, kai:
1) dalyvauti konkurse užsiregistruoja mažiau negu du dalyviai;
2) į konkurso dalyvių sąrašą įrašyti mažiau negu du konkurso dalyviai;
3) į potencialių konkurso laimėtojų sąrašą neįrašomas nė vienas konkurso dalyvis;
4) potencialiu konkurso laimėtoju laikomas konkurso dalyvis, vadovaujantis Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymu, nustatomas kaip neatitinka […]
11. Konkurse turi teisę dalyvauti Lietuvos Respublikos ir užsienio fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai, ar jungtinės veiklos  […]
1) Valstybinei energetikos reguliavimo tarybai pateikę dokumentus, įrodančius, kad:
a) konkurso dalyvis atitinka europinės ir transatlantinės integracijos kriterijus, numatytus Lietuvos Respublikos Konstitucijos 47 straipsnio 3 dalies įgyvendinimo konsti […]
b) nuosavybės teise įsigiję konkurso dalyvio akcijų, teisių, pajų ar kapitalo dalių (toliau – akcijos) fiziniai ar juridiniai asmenys arba kiti ūkio subjektai (toliau – t […]
c) asmenys, kurie nėra konkurso dalyvio tiesioginiai akcininkai, netiesioginiai akcininkai ir (ar) galutiniai naudos gavėjai ir kuriems yra perleistos balsavimo teisės ši […]
d) kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės asmuo atitinka šio punkto a, b ir c papunkčių nuostatas;
2) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad, konkurso dalyvį pripažinus konkurso laimėtoju, laimėtojas, įgyvendindamas elektrinių plėtros jūr […]
3) Valstybinei energetikos reguliavimo tarybai pateikę Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytus dokumentus, patvirtinančius dalyvio atitiktį Vyr […]
4) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad įsipareigoja prisiimti atsakomybę už prisijungimą prie elektros perdavimo tinklų sausumos teritor […]
5) pasirašę Elektros energetikos įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą ir pateikę Elektros energetikos įstatymo 21^1 straipsnio 1 dalyje nurodytą as […]
6) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad statys naujas elektrines ar įrengs anksčiau neeksploatuotas elektrines, kurių statybai ar įrengim […]
7) Valstybinei energetikos reguliavimo tarybai sumokėję konkurso dalyvio mokestį, kuris Valstybinės energetikos reguliavimo tarybos nustatomas įvertinus konkurso organiza […]
8) įrenginiams įsigyti nėra pasinaudoję šio įstatymo 20 straipsnio 24 dalyje nurodytais paramos šaltiniais. Ši nuostata netaikoma asmenims, dalyvaujantiems šio įstatymo 2 […]
9) nėra iškelta bankroto byla arba kreditoriai nevykdo bankroto procedūrų ne teismo tvarka;
10) nėra iškelta restruktūrizavimo byla;
11) nėra priimtas teismo, kreditorių ar juridinio asmens dalyvių sprendimas likviduoti juridinį asmenį;
12) yra vykdomi įsipareigojimai, susiję su mokesčių mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su mokesčių mokėjimu, jeigu jo neįvykdytų įsipareigoj […]
13) yra įvykdyti įsipareigojimai, susiję su viešuosius interesus atitinkančių paslaugų lėšų mokėjimu, arba suderintas šių įsipareigojimų įvykdymo grafikas;
14) yra vykdomi įsipareigojimai, susiję su socialinio draudimo įmokų mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su socialinio draudimo įmokų mokėjim […]
15) per pastaruosius 5 metus nėra įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikalstamas veikas nuosavybei, turtinėms teisėms ir turtiniams interesams, intelektin […]
16) juridinio asmens vadovas ar valdymo organo narys (nariai), ūkinės bendrijos tikrasis narys (nariai) ar fizinis asmuo neturi neišnykusio ar nepanaikinto teistumo arba  […]
17) pateikę informaciją apie pagrindinius planuojamo įgyvendinti elektrinių plėtros jūrinėje teritorijoje projekto etapus, planuojamus statybų ir kitų susijusių darbų įgy […]
18) pateikę Valstybinei energetikos reguliavimo tarybai patvirtinimą, kad, laimėję konkursą, įsipareigoja per ne ilgesnį kaip 3 mėnesių laikotarpį, kai konkurso laimėtoja […]
12. Vertinant tiesioginių akcininkų, netiesioginių akcininkų, galutinių naudos gavėjų ir trečiųjų asmenų akcijų ir balsavimo teisių procentinę išraišką, taikomi šie princ […]
1) netiesioginis akcininkas ir (ar) galutinis naudos gavėjas neatitinka europinės ir transatlantinės integracijos kriterijų, jo turima akcijų paketo dalis nustatoma pagal […]
2) du ar daugiau tiesioginių akcininkų, netiesioginių akcininkų ir (ar) galutinių naudos gavėjų neatitinka europinės ir transatlantinės integracijos kriterijų, o jų kiekv […]
3) tiesioginiams akcininkams, netiesioginiams akcininkams, galutiniams naudos gavėjams ir (ar) tretiesiems asmenims yra perleistos kitų tiesioginių akcininkų, netiesiogin […]
4) konkurso dalyvis, jo tiesioginiai akcininkai ir (ar) jo netiesioginiai akcininkai yra bendrovės, kurių vertybiniais popieriais prekiaujama reguliuojamoje rinkoje, vert […]
13. Šio straipsnio 11 dalies 1, 8–16 punktuose numatytus reikalavimus privalo atitikti kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės dalyvis.
14. Valstybinė energetikos reguliavimo taryba prieš vieną mėnesį iki didžiausios galimos sandorio kainos paskelbimo dienos parengia ir viešai skelbia informaciją, reikali […]
1) vidutinį metinį elektros energijos gamybos kiekį;
2) vidutines kintamąsias ir pastoviąsias veiklos sąnaudas;
3) vidutines santykines investicijas į elektrinių įrengimą ir jų prijungimą prie elektros tinklų, įskaitant transformatorių pastotės sausumos teritorijoje plėtros sąnauda […]
4) paramos taikymo laikotarpį;
5) diskonto normą;
6) elektrinės naudingo eksploatavimo laikotarpį.
15. Elektros energijos gamyba skatinama 15 metų laikotarpiu elektros energija prekiaujant pagal atsinaujinančių išteklių elektros energijos pirkimo–pardavimo sutartis ir  […]
1) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra mažesnė už sandorio kainą, viešuosius interesus atitinkančių paslaugų lėšų admi […]
2) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra didesnė už sandorio kainą, gamintojas viešuosius interesus atitinkančių paslaug […]
3) šios dalies 1 ir 2 punktuose nurodytos lėšos už praėjusius kalendorinius metus mokamos iki einamųjų metų vasario 15 dienos už pagamintą ir į elektros tinklus patiektą  […]
16. Vyriausybės nustatyta tvarka gamintojui viešuosius interesus atitinkančių paslaugų lėšos nemokamos už laikotarpį, kurį kitos paros prekybos elektros energijos biržoje […]
17. Konkurso dalyviai kartu su Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytais dokumentais privalo pateikti pasiūlymus dėl pageidaujamos sandorio kain […]
1) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra didesnė už nulį, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, pasiūlęs mažiausią […]
2) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra lygi nuliui, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, nurodęs didžiausią vys […]
18. Valstybinė energetikos reguliavimo taryba ne vėliau kaip per 5 darbo dienas nuo potencialaus konkurso laimėtojo nustatymo inicijuoja jo patikrą dėl atitikties naciona […]
19. Konkurso laimėtojas įrengia, eksploatuoja, nuosavybės teise valdo infrastruktūrą, reikalingą atsinaujinančius išteklius naudojančioms elektrinėms prijungti prie elektros perdavimo tinklų, nuo šių elektrinių iki elektros tinklų operatoriaus nurodyto prijungimo taško ir atsakomybės ribų transformatorių pastotėje sausumos teritorijoje. Konkurso laimėtojas elektros tinklų operatoriaus nustatyta tvarka padengia elektros tinklų operatoriaus patirtas transformatorių pastotės sausumos teritorijoje plėtros, reikalingos šioms elektrinėms prijungti, sąnaudas. Kai į transformatorių pastotę yra prijungiama daugiau negu viena elektrinė, transformatorių pastotės sausumos teritorijoje plėtros sąnaudos tarp elektrinių vystytojų padalijamos proporcingai jungiamų elektrinių leistinai generuoti galiai.
20. Konkurso laimėtojas, gavęs leidimą plėtrai ir eksploatacijai, įgyja teisę naudoti jūrinės teritorijos dalį (dalis), nustatytą (nustatytas) Vyriausybės nutarime dėl el […]
21. Vyriausybės įgaliota institucija savo interneto svetainėje šio straipsnio 1 dalyje numatytų veiksmų atlikimo išlaidas viešai paskelbia per 5 kalendorines dienas nuo š […]
22. Atsiradus papildomų elektros energijos gamybos pajėgumų plėtros poreikiui, Vyriausybės įgaliota institucija įvertina jų įrengimo tikslingumą ir prireikus peržiūri ar  […]
23. Leidimai plėtrai ir eksploatacijai šio įstatymo nustatyta tvarka ir sąlygomis išduodami fiziniams asmenims arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims […]
24. Konkurso laimėtojo atitikties šio straipsnio 23 dalyje nurodytiems reikalavimams įvertinimo tvarka ir įspėjimo apie leidimo plėtrai ir eksploatacijai galiojimo sustab […]
25. Asmuo, gavęs leidimą plėtrai ir eksploatacijai, neturi teisės įgalioti kitų asmenų verstis šiame leidime nurodyta veikla arba perduoti jiems šios teisės pagal sutartį […]
1) per 3 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti statybą leidžiantį dokumentą;
2) per 6 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti leidimą gaminti elektros energiją ketinimų protokole nurodytai elektrinės leistinai generuoti gal […]
3) nedidinti leidime plėtrai ir eksploatacijai numatytos leistinos generuoti galios, nemažinti leidime plėtrai ir eksploatacijai numatytos įrengtosios galios ir neplėsti  […]
4) laiku ir tinkamai vykdyti pagal šio straipsnio 11 dalies 2 ir 18 punktus prisiimtus įsipareigojimus;
5) Vyriausybės nustatyta tvarka ir terminais Lietuvos energetikos agentūrai teikti ataskaitas apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą ir  […]
26. Už leidimų plėtrai ir eksploatacijai reguliuojamos veiklos sąlygų pažeidimus Valstybinė energetikos reguliavimo taryba įspėja šio leidimo turėtoją apie galimą leidimo […]
27. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba sustabdo, jeigu:
1) išdavus leidimą plėtrai ir eksploatacijai leidimo galiojimo laikotarpiu paaiškėja, kad konkursui pateiktuose dokumentuose pateikti netikslūs duomenys arba duomenys tur […]
2) leidimo plėtrai ir eksploatacijai turėtojas pažeidė šio straipsnio 25 dalies 2 ir 3 punktuose nustatytas reguliuojamos veiklos sąlygas, išskyrus atvejus, kai pastatoma […]
3) leidimo plėtrai ir eksploatacijai turėtojas ilgiau negu vienus metus nevykdo įsipareigojimų, susijusių su mokesčių, įskaitant socialinio draudimo įmokas, taip pat, kai […]
4) leidimo plėtrai ir eksploatacijai turėtojas leidimo galiojimo laikotarpiu neatitinka šio straipsnio 23 dalyje nurodyto reikalavimo dėl atitikties europinės ir transatl […]
28. Kai leidimo plėtrai ir eksploatacijai turėtojas per Valstybinės energetikos reguliavimo tarybos nustatytą laikotarpį pateikia dokumentus, įrodančius, kad šio straipsn […]
29. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba panaikina, jeigu:
1) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas jau buvo sustabdytas, pakartotinai per 12 mėnesių nuo šio leidimo galiojimo sustabdymo dienos paž […]
2) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 27 dalies 1 punkte nurodytu pagrindu, per pažeidimams pašalinti nustat […]
3) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 27 dalies 2, 3 ar 4 punkte nurodytais pagrindais, per pažeidimams paša […]
4) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas, vykdo leidime nurodytą veiklą;
5) leidimą plėtrai ir eksploatacijai turintis juridinis asmuo pasibaigė jį likvidavus ar reorganizavus;
6) fizinis asmuo, turėjęs leidimą plėtrai ir eksploatacijai, miršta;
7) leidimo plėtrai ir eksploatacijai turėtojas Valstybinei energetikos reguliavimo tarybai pateikia prašymą panaikinti leidimo plėtrai ir eksploatacijai galiojimą.
30. Valstybinė energetikos reguliavimo taryba prižiūri, kaip laikomasi leidime plėtrai ir eksploatacijai nustatytų reguliuojamos veiklos sąlygų.
31. Šiame straipsnyje nurodyto konkurso dalyvis, pagal šio straipsnio 18 dalį pripažintas konkurso laimėtoju, per 5 metus nuo leidimo gaminti elektros energiją gavimo die […]
32. Šio įstatymo 22^1 straipsnyje nurodyto konkurso dalyvis, pagal šio straipsnio 18 dalį pripažintas konkurso laimėtoju, per 60 kalendorinių dienų nuo paskelbimo konkurs […]
33. Kai perdavimo sistemos operatorius Elektros energetikos įstatymo 21^1 straipsnyje nustatyta tvarka ir sąlygomis pasinaudoja konkurso dalyvio pateiktu prievolių įvykdy […]
34. Leidimo plėtrai ir eksploatacijai turėtojas Vyriausybės nustatyta tvarka į atskirą valstybės iždo sąskaitą lėšas perveda šiais atvejais:
1) kai nesilaiko pagal šio straipsnio 11 dalies 2 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus į […]
2) kai nesilaiko pagal šio straipsnio 11 dalies 18 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus  […]
3) kai nesilaiko šio straipsnio 25 dalies 1 punkte nustatytų veiklos sąlygų ir per 3 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos nėra gavęs statybą leidžian […]
4) kai nesilaiko šio straipsnio 25 dalies 5 punkte nustatytų veiklos sąlygų ir neteikia ataskaitų apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą […]
5) kai vykdant šio straipsnio 11 dalies 2 punkte nustatytus reikalavimus konkurso laimėtojas yra įpareigojamas pervesti lėšas į valstybės iždo sąskaitą.
35. Pagal šio straipsnio 31–34 dalis gautos lėšos yra kaupiamos atskiroje valstybės iždo sąskaitoje, kuri skelbiama Energetikos ministerijos interneto svetainėje, ir Vyri […]
36. Elektros energija, pagaminta iš atsinaujinančių išteklių, taip pat elektros energija, pagaminta elektrinėse jų technologinių bandymų metu, kai elektrinė yra prijungta […]
37. Teritorijų, reikalingų prijungti atsinaujinančius energijos išteklius naudojančias elektrines, planuojamas plėtoti jūrinės teritorijos dalyje (dalyse), prie elektros  […]

OLDER EDITION (2023-12-05) of the citing provision (22 str. 26 d.):
23. Leidimai plėtrai ir eksploatacijai šio įstatymo nustatyta tvarka ir sąlygomis išduodami fiziniams asmenims arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims, kitų valstybių narių juridinių asmenų ar kitų organizacijų padaliniams, įsteigtiems Lietuvos Respublikoje, kurie šio straipsnio 18 dalyje nustatyta tvarka pripažinti konkurso laimėtojais ir kurie pateikia įsipareigojimą visą leidimo plėtrai ir eksploatacijai galiojimo laikotarpį atitikti europinės ir transatlantinės integracijos kriterijus, vadovaudamiesi šio straipsnio 11 dalies 1 punktu ir 12 dalyje nustatytais principais. Kai konkurso laimėtojas, siekdamas gauti leidimą plėtrai ir eksploatacijai, įsteigia juridinį asmenį ar kitos organizacijos padalinį Lietuvos Respublikoje, leidimas plėtrai ir eksploatacijai išduodamas konkurso laimėtojo Lietuvos Respublikoje įsteigtam juridiniam asmeniui, kitų valstybių narių juridinio asmens ar kitos organizacijos padaliniui. Šiuo atveju konkurso laimėtojas turi laiduoti Valstybinei energetikos reguliavimo tarybai jos nustatyta tvarka, kad jo įsteigtas juridinis asmuo ar kitos organizacijos padalinys vykdys šio straipsnio 11 dalyje nurodytas prievoles ir tinkamai įgyvendins šiame įstatyme nustatytus reikalavimus, taikomus atsinaujinančius išteklius naudojančių elektrinių plėtrai ir eksploatacijai jūrinėje teritorijoje. Šiam juridiniam asmeniui ar kitos organizacijos padaliniui mutatis mutandis taikomos šioje dalyje ir šio straipsnio 11 dalyje nustatytos sąlygos.

OLDER EDITION (2023-12-05) of the citing provision (22 str. 30 d.):
26. Už leidimų plėtrai ir eksploatacijai reguliuojamos veiklos sąlygų pažeidimus Valstybinė energetikos reguliavimo taryba įspėja šio leidimo turėtoją apie galimą leidimo galiojimo sustabdymą šio straipsnio 27 dalyje nustatytais pagrindais ir šioje dalyje nustatytais terminais nepašalinus reguliuojamos veiklos pažeidimų, sustabdo jų galiojimą arba informuoja apie šio leidimo galiojimo panaikinimą šio straipsnio 29 dalyje nustatytais pagrindais. Leidimo plėtrai ir eksploatacijai turėtojui, kuris yra įspėtas apie leidimo galiojimo sustabdymą ar kurio leidimo galiojimas yra sustabdytas, nustatomas 30 kalendorinių dienų laikotarpis, per kurį turi būti pašalinti reguliuojamos veiklos pažeidimai. Pažeidimams pašalinti gali būti nustatomas ilgesnis laikotarpis, jeigu tai reikalinga dėl objektyvių priežasčių: dėl nuo leidimo turėtojo nepriklausančių priežasčių – valstybės, kitų asmenų veiksmų ar neveikimo arba nenugalimos jėgos aplinkybių – leidimo turėtojas šio straipsnio 25 dalyje nustatytais terminais negauna statybą leidžiančio dokumento ar leidimo gaminti elektros energiją. Laikotarpis pažeidimams pašalinti nustatomas atsižvelgiant į jiems pašalinti reikalingą laikotarpį ir negali būti ilgesnis kaip 90 kalendorinių dienų, išskyrus atvejus, kai pažeidimams, įvykusiems dėl valstybės, kitų asmenų veiksmų ar neveikimo arba nenugalimos jėgos aplinkybių, pašalinti reikalingas ilgesnis laikotarpis.

### 14a00a57612a
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „29 dalyje“ veda į  atsinaujinančių išteklių energetikos įstatymas 22 str. 29 d., bet tekstas, kuris ten buvo 2023-12-05 redakcijoje, dabar yra 22 str. 33 d.
Reference: „29 dalyje“ at 22 str. 11 d. 17 p.

### d5c674cc0174
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „19 dalyje“ veda į  atsinaujinančių išteklių energetikos įstatymas 22 str. 19 d., bet tekstas, kuris ten buvo 2023-12-05 redakcijoje, dabar yra 22 str. 20 d.
Reference: „19 dalyje“ at 22 str. 26 d.

### 34d1eb85738c
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „29 dalyje“ veda į  atsinaujinančių išteklių energetikos įstatymas 22 str. 29 d., bet tekstas, kuris ten buvo 2023-12-05 redakcijoje, dabar yra 22 str. 33 d.
Reference: „29 dalyje“ at 22 str. 30 d.

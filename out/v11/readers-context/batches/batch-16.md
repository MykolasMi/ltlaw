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

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio Įstatymo sąvokos
1. Apmokestinamasis vienetas (toliau – vienetas) – Lietuvos apmokestinamasis vienetas ir užsienio apmokestinamasis vienetas.
2. Lietuvos apmokestinamasis vienetas (toliau – Lietuvos vienetas) – juridinis asmuo, įregistruotas Lietuvos Respublikos teisės aktų nustatyta tvarka, Lietuvos Respubliko […]
TAR pastaba. 2 straipsnio 2 dalies nuostatos yra taikomos apskaičiuojant ir deklaruojant 2023 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
3. Užsienio apmokestinamasis vienetas (toliau – užsienio vienetas) – užsienio valstybės juridinis asmuo ar organizacija, kurių buveinė yra užsienio valstybėje ir kurie įs […]
4. Kontroliuojamasis apmokestinamasis vienetas (toliau – kontroliuojamasis vienetas) – vienetas, laikomas kontroliuojamu kito vieneto arba nuolatinio gyventojo (toliau –  […]
1) jis yra kontroliuojančio asmens kontroliuojamas paskutinę mokestinio laikotarpio dieną ir
2) jame kontroliuojantis asmuo tiesiogiai ar netiesiogiai valdo daugiau kaip 50 procentų akcijų (dalių, pajų) ar kitų teisių į paskirstytinojo pelno dalį arba išimtinių t […]
3) jame kontroliuojantis asmuo kartu su susijusiais asmenimis valdo daugiau kaip 50 procentų akcijų (dalių, pajų) ar kitų teisių į paskirstytinojo pelno dalį arba išimtin […]
4^1. Kontroliuojamasis užsienio apmokestinamasis subjektas (toliau – kontroliuojamasis užsienio subjektas):
1) kontroliuojamasis užsienio apmokestinamasis vienetas;
2) Lietuvos vieneto nuolatinė buveinė, kurios pajamos nepriskiriamos Lietuvos vieneto mokesčio bazei pagal šio Įstatymo 4 straipsnio 1 dalį.
4^2. Kontroliuojamasis užsienio apmokestinamasis vienetas (toliau – kontroliuojamasis užsienio vienetas) – užsienio vienetas, kuriame Lietuvos vienetas vienas arba kartu  […]
5. Pelno nesiekiantis vienetas – vienetas, kurio veiklos tikslas nėra pelno siekimas ir kuris pagal jo veiklą reglamentuojančius teisės aktus gauto pelno neturi teisės sk […]
6. Vieneto dalyvis – asmuo, kuris turi nuosavybės teisę į vieneto turtą, arba asmuo, kuris neišsaugo nuosavybės teisių į vieneto turtą, bet įgyja prievolinių teisių ir (a […]
7. Vienetų grupė – grupė, kurią sudaro patronuojantysis vienetas ir jo patronuojamasis (dukterinis) arba keli patronuojamieji (dukteriniai) vienetai, kuriuose patronuojan […]
8. Asocijuoti asmenys – asmenys (vienetai arba fiziniai asmenys), kai jie atitinka bent vieną iš šių kriterijų:
1) yra susiję asmenys;
2) gali vienas kitam daryti įtaką, dėl kurios tarpusavio sandorių arba ūkinių operacijų sąlygos būtų kitokios negu tuo atveju, jeigu kiekvienas šių asmenų siektų sau maks […]
9. Atlikėjo veikla – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
10. Fiksuotas pelno mokestis – pelno mokestis, kuris gali būti mokamas šio Įstatymo 38^(1) straipsnio nustatytais atvejais ir kurio bazė apskaičiuojama priklausomai nuo k […]
10^1. Filmo dalies gamyba – filmo kūrybinio sumanymo įgyvendinimo etapas, kurio metu filmuojant pagal Lietuvos Respublikos Vyriausybės įgaliotos institucijos nustatytus k […]
10^2. Finansinė priemonė – priemonė, lemianti finansavimo (lėšų skolinimo) arba nuosavybės vertybinių popierių grąžą, įskaitant išvestines finansines priemones.
11. Honoraras – atlyginimas už autorine licencine sutartimi suteiktą teisę panaudoti kūrinį, atlyginimas už suteiktas gretutines teises, pajamos, gautos kaip atlyginimas  […]
12. Indėlis – kredito įstaigoje laikomos piniginės lėšos, kai kredito įstaiga įsipareigoja jas grąžinti bei už jas mokėti palūkanas. Indėliu nelaikomos piniginės lėšos, į […]
12^1. Investicinis projektas – vieneto investicijos į šio Įstatymo 46^1 straipsnio 1 dalies 1 punkte nurodytą ilgalaikį turtą, skirtos naujų, papildomų produktų gamybai a […]
13. Išvestinė finansinė priemonė – finansinis instrumentas (būsimasis sandoris, išankstinis sandoris ar kitas), kurio vertė arba kaina susijusi su prekių, kuriomis šis in […]
14. Jūrų laivo naudingoji talpa (jūrų laivo grynoji talpa) (toliau – jūrų laivo NT) – naudingoji talpa, nurodyta jūrų laivo tarptautiniame tonažo sertifikate, išduotame p […]
15. Laivybos vienetas – Lietuvos apmokestinamasis vienetas arba užsienio apmokestinamasis vienetas, įregistruotas ar kitaip organizuotas Europos ekonominės erdvės valstyb […]
15^1. Kolektyvinio investavimo subjektas – kolektyvinio investavimo subjektas, kaip ši sąvoka apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme, i […]
16. Kompiuterio programa – kaip ši sąvoka apibrėžta Lietuvos Respublikos autorių teisių ir gretutinių teisių įstatyme.
16^1. Lietuvos filmo gamintojas – fizinis asmuo – nuolatinis Lietuvos gyventojas arba Europos ekonominės erdvės valstybės pilietis, veikiantis per nuolatinę bazę Lietuvoj […]
16^2. Lietuvos hibridinis subjektas – subjektas, išskyrus kolektyvinio investavimo subjektą, arba darinys, kuriame 50 procentų ar daugiau akcijų (dalių, pajų), balsavimo  […]
17. Lietuvos Respublikos teritorija – Lietuvos Respublikos teritorija ir greta Lietuvos Respublikos teritorinių vandenų esantis plotas, kuriame pagal Lietuvos Respublikos […]
17^1. Mokestinės tvarkos neatitikimas – situacija, kai dėl skirtingo finansinių priemonių, pagal jas atliktų mokėjimų ar jų perleidimo kvalifikavimo, taip pat vienetų, nu […]
17^2. Mokestinės tvarkos neatitikimas dėl finansinės priemonės perleidimo – mokestinės tvarkos neatitikimas, kai dėl finansinės priemonės perleidimo gauta grąža mokesčių  […]
18. Moksliniai tyrimai ir eksperimentinė plėtra – kaip šios sąvokos apibrėžtos Lietuvos Respublikos mokslo ir studijų įstatyme.
18^1. Nauda iš jūrų laivo perleidimo sutarties ar įsigijimo finansavimo sutarties – laivybos vieneto pajamos, gaunamos jūrų laivą perleidžiančiam asmeniui atsisakius visų […]
19. Neigiama prestižo vertė – dydis, kuriuo, įsigyjant kito vieneto veiklą kaip kompleksą ar jo veiklos dalį kaip teisių ir prievolių visumą, organizaciniu požiūriu sudar […]
20. Nekilnojamasis pagal prigimtį daiktas – daiktas, kuris yra nekilnojamas pagal prigimtį, t. y. žemė ar kitas daiktas, kurio negalima perkelti iš vienos vietos į kitą n […]
21. Nuolatinė bazė – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
22. Nuolatinė buveinė – užsienio vieneto veiklos Lietuvos Respublikoje arba Lietuvos vieneto veiklos užsienio valstybėje vieta, įskaitant veiklos vykdymą visoje arba tam  […]
23. Nuolatinis Lietuvos gyventojas – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
24. Pajamos – visos iš Lietuvos ir ne Lietuvos šaltinių uždirbtos ir (arba) gautos visų rūšių pajamos pinigais ir (arba) ne pinigais.
25. Pajamos iš paskirstytojo pelno – pajamos, įskaitant dividendus, gaunamos skirstant pelną vieneto dalyviams. Kai neribotos civilinės atsakomybės vieneto pelnas, apmoke […]
26. Pajamos, kurių šaltinis yra Lietuvos Respublikos teritorijoje (toliau – pajamos, kurių šaltinis yra Lietuvos Respublikoje):
1) iš nuolatinių Lietuvos gyventojų, nenuolatinių Lietuvos gyventojų per nuolatines bazes, Lietuvos vienetų bei užsienio vienetų per nuolatines buveines gautos palūkanos, […]
2) pajamos iš Lietuvos vienetų paskirstytojo pelno ir išmokos už stebėtojų tarybos narių veiklą;.
3) pajamos iš veiklos Lietuvos Respublikoje;
4) transportavimo, kuris prasideda Lietuvos Respublikos teritorijoje ir baigiasi užsienyje arba prasideda užsienyje ir baigiasi Lietuvos Respublikos teritorijoje, pajamos […]
5) tarptautinių telekomunikacijų pajamos.
27. Pajamos, kurių šaltinis yra ne Lietuvos Respublikos teritorijoje (toliau – pajamos, kurių šaltinis yra ne Lietuvos Respublikoje) – visos pajamos, išskyrus pajamas, ku […]
28. Palūkanos – atlyginimas už pinigų skolinimą.
28^1. Pajamos iš žemės ūkio veiklos – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
29. Pozityviosios pajamos – kontroliuojamojo užsienio subjekto pajamos ar jų dalis, įskaitomos į Lietuvos vieneto pajamas šio Įstatymo 39 straipsnyje nustatyta tvarka. Ko […]
30. Prestižo vertė – dydis, kuriuo, įsigyjant kito vieneto veiklą kaip kompleksą ar jo veiklos dalį kaip teisių ir prievolių visumą, organizaciniu požiūriu sudarančią aut […]
30^1. Rizikos ir privataus kapitalo subjektas – vienetas, kurio pagrindinė vykdoma veikla yra laikinas lėšų iš nesusijusių asmenų ir (arba) viešųjų lėšų pritraukimas ir š […]
31. Sąnaudos – visos išlaidos, patirtos uždirbant pajamas.
32. Sporto veikla – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
32^1. Struktūrinis susitarimas – susitarimas, kurio sąlygoms poveikį turi mokestinės tvarkos neatitikimas ir dėl jo gaunama mokestinė nauda, arba susitarimas, kuriuo siek […]
33. Susiję asmenys – asmenys laikomi susijusiais, jei bet kurią ataskaitinio mokestinio laikotarpio arba mokestinio laikotarpio, buvusio prieš ataskaitinį mokestinį laiko […]
1) vienetas ir jo dalyviai;
2) vienetas ir jo valdymo organų nariai;
3) vienetas ir jo dalyvių arba valdymo organų narių sutuoktiniai, sužadėtiniai, sugyventiniai, kiti fiziniai asmenys, susiję su šio vieneto dalyviais arba valdymo organų  […]
4) vienetų grupės narės;
5) vienetas ir kito vieneto dalyviai, turintys 25 procentus ar daugiau akcijų (pajų, dalių) tame kitame vienete, jei tie vienetai sudaro vieną vienetų grupę;
6) vienetas ir kito vieneto valdymo organų nariai, jei tie vienetai sudaro vieną vienetų grupę;
7) vienetas ir kito vieneto dalyvių, turinčių 25 procentus ar daugiau akcijų (pajų, dalių) tame kitame vienete, arba valdymo organų narių sutuoktiniai, sužadėtiniai, sugy […]
8) du vienetai, jei vienas jų tiesiogiai ar netiesiogiai (per vieną ar kelis vienetus ar fizinius asmenis) valdo 25 procentus ar daugiau kito akcijų (dalių, pajų) arba tu […]
9) du vienetai, jei tie patys dalyviai ar jų sutuoktiniai, sužadėtiniai, sugyventiniai, fiziniai asmenys, susiję giminystės ryšiais (tiesiąja giminystės linija iki antroj […]
10) vienetas ir jo nuolatinė buveinė, taip pat kito vieneto nuolatinė buveinė, jei tie vienetai sudaro vieną vienetų grupę;
11) vieneto nuolatinės buveinės;
12) vieneto nuolatinė buveinė ir kito vieneto nuolatinė buveinė, jei tie vienetai sudaro vieną vienetų grupę;
13) du vienetai, kai vienam iš jų priklauso sprendimų priėmimo teisė kitame.
34. Su tarptautiniu vežimu jūrų laivais tiesiogiai susijusi veikla – paslaugos, būtinos tarptautiniam vežimui jūrų laivais, ir (arba) kitos ekonomiškai svarbios priemonės […]
1) jūrų laivo valdymo, administracinės, eksploatavimo ir priežiūros paslaugos, tiesiogiai susijusios su tarptautiniu vežimu jūrų laivais (degalų įgijimas, įgulos, kuri ga […]
2) draudimo paslaugos, tiesiogiai susijusios su tarptautiniu vežimu jūrų laivais;
3) keleivių įlaipinimo į jūrų laivus ir (arba) išlaipinimo iš jų paslaugos;
4) krovinių pakrovimo į jūrų laivus ir (arba) iškrovimo iš jų paslaugos, įskaitant krovinių perkėlimą arba įpakavimą ir (arba) išpakavimą prieš pakrovimą arba netrukus po […]
5) konteinerių, būtinų prekėms vežti jūrų laive, išnuomojimas ar kitoks tiekimas užsakovui;
6) paslaugų, būtinų jūrų laive ir suteikiamų pačiame jūrų laive, teikimas ir prekių, reikalingų naudoti ar naudojamų jūrų laive, pardavimas tarptautinio keleivių vežimo m […]
7) gelbėjimo ir kitos pagalbos jūroje paslaugos, kai jas jūroje suteikia jūrų laivas;
8) laivybos vieneto nuosavybės teise valdomo jūrų laivo išnuomojimas pagal laivo nuomos be įgulos sutartį (bareboat charter out), kai pajamos pagal šią sutartį gaunamos n […]
9) trumpalaikės investicijos iš mokestinio laikotarpio pajamų, gautų iš tarptautinio vežimo jūrų laivais ir (arba) su tarptautiniu vežimu jūrų laivais tiesiogiai susijusi […]
10) reklamos ir rinkodaros paslaugos, kai ši veikla susijusi su reklaminės vietos jūrų laivuose išnuomojimu;
11) agentų ir laivų brokerių paslaugos, teikiamos laivybos vienetų nuosaviems jūrų laivams;
12) eksploatuojamo turto perleidimas, kai pagal pobūdį šis turtas priskiriamas jūrų transportui;
13) jūrų laivo įsigijimo finansavimas, įskaitant įsigijimo finansavimą per laivybos vieneto patronuojamąją įmonę, tarptautinio vežimo jūrų laivais arba tarptautinio vežim […]
14) naudos iš jūrų laivo perleidimo sutarties ar įsigijimo finansavimo sutarties, sudarytos siekiant vykdyti tarptautinio vežimo jūrų laivais arba tarptautinio vežimo jūr […]
35.^ Tarptautinis vežimas jūrų laivais – laivybos vieneto vykdomas keleivių ir (arba) krovinių vežimas jūrų laivais, kuriuos laivybos vienetas valdo nuosavybės teise arba […]
>>> 36. Tarptautinių telekomunikacijų pajamos – pajamos, gautos už telekomunikacijų paslaugas (kaip ši sąvoka apibrėžta Lietuvos Respublikos elektroninių ryšių įstatyme), jei teikiant šias paslaugas signalai perduodami, komutuojami ir programos siunčiamos iš Lietuvos Respublikos teritorijos į užsienį arba iš užsienio į Lietuvos Respublikos teritoriją.
37. Tikroji rinkos kaina – suma, už kurią gali būti apsikeista turtu arba kuria, sudarius tiesioginį sandorį, gali būti įskaitytas nepriklausomų ir ketinančių pirkti arba […]
38. Tikslinė teritorija – užsienio valstybė arba zona, įtraukta į finansų ministro nustatytą Tikslinių teritorijų sąrašą. Į šį sąrašą užsienio valstybė arba zona įtraukia […]
1) šioje teritorijoje analogiško mokesčio tarifas yra mažesnis kaip 75 procentai šio Įstatymo 5 straipsnio 1 dalies 1 punkte nustatyto tarifo;
2) šioje teritorijoje taikomos skirtingos apmokestinimo analogišku mokesčiu taisyklės – pagal tai, kokioje valstybėje yra įregistruotas ar kitaip organizuotas kontroliuoj […]
3) šioje teritorijoje taikomos skirtingos apmokestinimo analogišku mokesčiu taisyklės – pagal tai, kokioje valstybėje vykdoma veikla;
4) kontroliuojamasis apmokestinamasis vienetas yra sudaręs sutartį su tos valstybės mokesčio administratoriumi dėl mokesčio tarifo ar mokesčio bazės;
5) šioje teritorijoje nėra efektyvaus keitimosi informacija;
6) šioje teritorijoje nėra finansinio-administracinio skaidrumo: nevisiškai aiškios mokesčio administravimo taisyklės ir šių taisyklių taikymo tvarka nėra pateikiama kitų […]
39. Transportavimo pajamos – pajamos, gautos iš krovinių gabenimo geležinkelių, kelių, vandens, oro transportu naudojant nuosavus arba nuomojamus automobilius, laivus, or […]
39^1. Turto perkėlimas – operacija, kai vieneto turtas, naudojamas vieneto Lietuvos Respublikoje vykdomai veiklai, perkeliamas į užsienio valstybę ir pradedamas naudoti u […]
40. Veikla – bet kokio pobūdžio komercinė arba gamybinė veikla, kuria siekiama gauti ir (arba) uždirbti pajamų ar kokios kitos ekonominės naudos.
41. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokesčių administravimo įstatyme, Lietuvos Respublikos civiliniame  […]

### 82643514ffaf
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „pajamos gautos už telekomunikacijų paslaugas“ apibrėžiama pagal  elektroninių ryšių įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos fizinių asmenų bankroto įstatymas
Citing article, whole:
25 straipsnis. Kreditorių susirinkimas
1. Pirmasis kreditorių susirinkimas turi įvykti ne vėliau kaip per 40 dienų nuo teismo nutarties dėl kreditorių reikalavimų tvirtinimo įsiteisėjimo dienos. Pirmajame kreditorių susirinkime išrenkamas kreditorių susirinkimo pirmininkas. Kreditorių susirinkimo pirmininku gali būti tik kreditorius arba jo įgaliotas atstovas. Kreditorių susirinkimo pirmininku negali būti fizinio asmens artimasis giminaitis, kaip apibrėžta Civilinio kodekso 3.135 straipsnyje, ar asmuo, susijęs su fiziniu asmeniu svainystės santykiais, kaip apibrėžta Civilinio kodekso 3.136 straipsnyje, ar juridinio asmens, kurio dalyviu, kolegialaus ar vienasmenio organo nariu yra fizinis asmuo, atstovas, fizinio asmens sutuoktinis ar sugyventinis. Ši nuostata netaikoma, kai kreditoriais yra tik šie asmenys. Kol kreditorių susirinkimo pirmininkas išrenkamas, kreditorių susirinkimui pirmininkauja bankroto administratorius. Kai kreditorių susirinkimo pirmininkas renkamas iš kelių asmenų, kreditorių susirinkimo pirmininku laikomas išrinktas tas asmuo, už kurį balsavusių kreditorių teismo patvirtintų reikalavimų suma yra didžiausia. Kai kreditorių susirinkimo pirmininkas renkamas iš vieno asmens, kreditorių susirinkimo pirmininku laikomas išrinktas tas asmuo, už kurį balsavo kreditoriai, kurių teismo patvirtintų reikalavimų suma vertine išraiška sudaro daugiau kaip pusę visų susirinkime dalyvaujančių kreditorių teismo patvirtintų reikalavimų sumos.
2. Įsiteisėjus teismo nutarčiai patvirtinti planą, kreditorių susirinkimai šaukiami ne rečiau kaip vieną kartą per pusmetį. Kreditorių susirinkimus šaukia bankroto administratorius. Apie šaukiamą kreditorių susirinkimą bankroto administratorius kreditoriams turi raštu pranešti ne vėliau kaip likus 10 dienų iki susirinkimo dienos, kartu pateikdamas ir siūlomą kreditorių susirinkimo darbotvarkę.
3. Pranešimas apie šaukiamą pirmąjį kreditorių susirinkimą kreditoriams turi būti pateiktas pasirašytinai, registruotąja pašto siunta, per antstolius, pasiuntinių paslaugų teikėjus arba elektroninių ryšių priemonėmis, jeigu užtikrinamas perduodamos informacijos saugumas ir galima nustatyti ir pranešimą siunčiančio, ir jį gaunančio asmens tapatybę. Jeigu pranešimas apie šaukiamą pirmąjį kreditorių susirinkimą pateiktas elektroninių ryšių priemonėmis, turi būti gautas patvirtinimas apie pranešimo gavimą. Pranešimas apie šaukiamus kitus kreditorių susirinkimus skelbiamas šio įstatymo 13 straipsnio 9 dalyje nurodytos Lietuvos Respublikos Vyriausybės įgaliotos institucijos tvarkomoje informacinėje sistemoje (toliau – informacinė sistema).
4. Kreditorius (kreditoriai), kurio (kurių) reikalavimų suma vertine išraiška sudaro ne mažiau kaip 10 procentų teismo patvirtintų visų kreditorių reikalavimų sumos, turi teisę pateikti prašymą bankroto administratoriui dėl kreditorių susirinkimo sušaukimo. Šiame prašyme turi būti nurodyti motyvai, dėl ko turėtų būti sušauktas kreditorių susirinkimas, ir pasiūlyta šio susirinkimo darbotvarkė. Bankroto administratorius, gavęs nurodytą prašymą, ne vėliau kaip per 15 darbo dienų nuo nurodyto prašymo gavimo dienos turi sušaukti kreditorių susirinkimą.
5. Kreditorių susirinkimuose turi teisę dalyvauti kreditoriai arba jų įgalioti atstovai, fizinis asmuo, jo sutuoktinis ar sugyventinis arba jų įgalioti atstovai ir bankroto administratorius. Teisę balsuoti kreditorių susirinkimuose turi tik kreditoriai. Kreditorių susirinkimuose kreditoriai balsuoja atvirai.
6. Kreditorių susirinkimas laikomas įvykusiu, jeigu jame dalyvavo arba iš anksto raštu balsavo kreditoriai, kurių reikalavimų suma didesnė kaip pusė visų kreditorių bendros teismo patvirtintų reikalavimų sumos.
7. Kreditorių susirinkimo sprendimas laikomas priimtu, kai už jį balsavo kreditoriai, kurių teismo patvirtintų reikalavimų suma vertine išraiška sudaro daugiau kaip pusę visų kreditorių teismo patvirtintų reikalavimų sumos, išskyrus šio įstatymo 8 straipsnio 3 dalyje ir 10 straipsnio 2 dalyje nustatytus atvejus.
8. Kreditorius turi teisę iš anksto raštu balsuoti dėl kiekvieno kreditorių susirinkimo darbotvarkėje įrašyto sprendimo projekto. Šie balsai įskaitomi į kreditorių susirinkimo balsavimo rezultatus ir apie tai turi būti paskelbta kreditorių susirinkimo metu.
>>> 9. Jeigu fizinio asmens kreditorių susirinkimas neįvyko, nes nebuvo kvorumo, bankroto administratorius per 15 dienų turi sušaukti pakartotinį kreditorių susirinkimą. Pakartotiniam kreditorių susirinkimui šio straipsnio [[5 dalies]] reikalavimai netaikomi. Pakartotinis kreditorių susirinkimas turi teisę priimti sprendimus tik pagal neįvykusio kreditorių susirinkimo darbotvarkę.
10. Pakartotiniame kreditorių susirinkime sprendimas laikomas priimtu, kai už jį balsavo kreditoriai, kurių teismo patvirtintų reikalavimų suma vertine išraiška sudaro daugiau kaip pusę visų susirinkime dalyvaujančių ir iš anksto raštu balsavusių kreditorių teismo patvirtintų reikalavimų sumos.
11. Kreditorių susirinkimo protokolą pasirašo kreditorių susirinkimo pirmininkas ar šio įstatymo 26 straipsnio 8 punkte nurodytas asmuo ir protokolą rašęs asmuo. Kreditorių susirinkimo pirmininkas privalo užtikrinti, kad ne vėliau kaip per 5 darbo dienas nuo kreditorių susirinkimo dienos kreditorių susirinkimo protokolo kopija būtų pateikta fiziniam asmeniui, bankroto administratoriui ir teismui.
12. Kreditorių susirinkimo sprendimai privalomi visiems kreditoriams, bankroto administratoriui ir fiziniam asmeniui. Kreditorių susirinkimo sprendimą kreditoriai, bankroto administratorius ar fizinis asmuo turi teisę apskųsti teismui ne vėliau kaip per 14 dienų nuo dienos, kurią kreditorius, bankroto administratorius ar fizinis asmuo sužinojo arba turėjo sužinoti apie sprendimo priėmimą.

Cited place: in the same article, shown above.

OLDER EDITION (2021-05-19) of the cited article:
25 straipsnis. Kreditorių susirinkimas
1. Pirmasis kreditorių susirinkimas turi įvykti ne vėliau kaip per 40 dienų nuo teismo nutarties dėl kreditorių reikalavimų tvirtinimo įsiteisėjimo dienos. Pirmajame kred […]
2. Įsiteisėjus teismo nutarčiai patvirtinti planą, kreditorių susirinkimai šaukiami ne rečiau kaip vieną kartą per pusmetį. Kreditorių susirinkimus šaukia bankroto admini […]
3. Kreditorius (kreditoriai), kurio (kurių) reikalavimų suma vertine išraiška sudaro ne mažiau kaip 10 procentų teismo patvirtintų visų kreditorių reikalavimų sumos, turi […]
4. Kreditorių susirinkimuose turi teisę dalyvauti kreditoriai arba jų įgalioti atstovai, fizinis asmuo, jo sutuoktinis ar sugyventinis arba jų įgalioti atstovai ir bankro […]
5. Kreditorių susirinkimas laikomas įvykusiu, jeigu jame dalyvavo arba iš anksto raštu balsavo kreditoriai, kurių reikalavimų suma didesnė kaip pusė visų kreditorių bendros teismo patvirtintų reikalavimų sumos.
6. Kreditorių susirinkimo sprendimas laikomas priimtu, kai už jį balsavo kreditoriai, kurių teismo patvirtintų reikalavimų suma vertine išraiška sudaro daugiau kaip pusę  […]
7. Kreditorius turi teisę iš anksto raštu balsuoti dėl kiekvieno kreditorių susirinkimo darbotvarkėje įrašyto sprendimo projekto. Šie balsai įskaitomi į kreditorių susiri […]
8. Jeigu fizinio asmens kreditorių susirinkimas neįvyko, nes nebuvo kvorumo, bankroto administratorius per 15 dienų turi sušaukti pakartotinį kreditorių susirinkimą. Paka […]
9. Pakartotiniame kreditorių susirinkime sprendimas laikomas priimtu, kai už jį balsavo kreditoriai, kurių teismo patvirtintų reikalavimų suma vertine išraiška sudaro dau […]
10. Kreditorių susirinkimo protokolą pasirašo kreditorių susirinkimo pirmininkas ar šio įstatymo 26 straipsnio 8 punkte nurodytas asmuo ir protokolą rašęs asmuo. Kreditor […]
11. Kreditorių susirinkimo sprendimai privalomi visiems kreditoriams, bankroto administratoriui ir fiziniam asmeniui. Kreditorių susirinkimo sprendimą kreditoriai, bankro […]

OLDER EDITION (2021-05-19) of the citing provision (25 str. 9 d.):
8. Jeigu fizinio asmens kreditorių susirinkimas neįvyko, nes nebuvo kvorumo, bankroto administratorius per 15 dienų turi sušaukti pakartotinį kreditorių susirinkimą. Pakartotiniam kreditorių susirinkimui šio straipsnio 5 dalies reikalavimai netaikomi. Pakartotinis kreditorių susirinkimas turi teisę priimti sprendimus tik pagal neįvykusio kreditorių susirinkimo darbotvarkę.

### 5d07a4416b95
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalies“ veda į  fizinių asmenų bankroto įstatymas 25 str. 5 d., bet tekstas, kuris ten buvo 2021-05-19 redakcijoje, dabar yra 25 str. 6 d.
Reference: „5 dalies“ at 25 str. 9 d.

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 43 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 43 straipsnio pakeitimas
1. Pakeisti 43 straipsnio 1 dalies 2 punktą ir jį išdėstyti taip:
„2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. yra ne mažesnis kaip 1 000 kWh, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2020 m. birželio 1 d. iki 2022 m. birželio 30 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;“.
2. Pakeisti 43 straipsnio 2 dalies 1 punktą ir jį išdėstyti taip:
>>> „1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie sutarties su visuomeniniu tiekėju nutraukimą, jų pareigą pasirinkti nepriklausomą tiekėją iki šio straipsnio 1 dalies 2 ar 3 punkte nurodytos datos, numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą vartotojams per nustatytą terminą nepasirinkus nepriklausomo tiekėjo, įskaitant informaciją apie garantinį elektros energijos tiekėją, garantinio tiekimo pradžią ir garantinio tiekimo sąlygas, numatytas šio straipsnio 12 dalyje ir šio įstatymo 44 straipsnyje, naujų sutarčių sudarymą ir ankstesnių sutarčių pasibaigimą, taip pat apie tai, kad skirstomųjų tinklų operatorius perduos jų asmens duomenis nepriklausomiems tiekėjams pasiūlymo dėl elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikimo tikslu, nurodant, kokiais terminais ir kokie asmens duomenys bus perduoti to pageidaujantiems nepriklausomiems tiekėjams, ir apie tai, kad šie vartotojai turi teisę pranešti skirstomųjų tinklų operatoriui apie savo nesutikimą dėl jų asmens duomenų perdavimo nepriklausomiems tiekėjams;“.

### x45558989a3c
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-08-01 ankstesnis už priėmimo datą 2021-11-04 | limit: 2021-08-01, adopted: 2021-11-04

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
256 straipsnis. Reikalavimų dėl Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nustatytų teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, pažeidimas
1. Prašymo įregistruoti nustatytas Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytas teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygos, Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytos teritorijos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
3. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytų teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, ir neįregistravus jų Nekilnojamojo turto registre
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio eurų.
5. Ūkinės ir (ar) kitokios veiklos vykdymas nustatytose Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytose teritorijose pažeidžiant šiose teritorijose taikomas specialiąsias žemės naudojimo sąlygas
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų septyniasdešimt iki vieno tūkstančio eurų.
7. Ūkinės ir (ar) kitokios veiklos vykdymas paviršiniuose vandens telkiniuose pažeidžiant šiuose vandens telkiniuose taikomas specialiąsias žemės naudojimo sąlygas
užtraukia baudą asmenims nuo trijų šimtų iki penkių šimtų šešiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų iki vieno tūkstančio keturių šimtų penkiasdešimt eurų.
>>> 8. Šio straipsnio [[7 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo penkių šimtų penkiasdešimt iki vieno tūkstančio dviejų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo vieno tūkstančio dviejų šimtų iki dviejų tūkstančių trijų šimtų eurų.

Cited place: in the same article, shown above.

### 9f58611e760a
Tool says: the cited place does not exist in the same law.
Details: „7 dalyje“ → Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įs 256 str. 7 d.
Reference: „7 dalyje“ at 256 str. 8 d.

---

## Lietuvos Respublikos tarptautinių operacijų, pratybų ir kitų karinio bendradarbiavimo renginių įstatymas
Citing article, whole:
4 straipsnis. Lietuvos Respublikos karinių vienetų dalyvavimo tarptautinėse operacijose formos ir sąlygos
1. Lietuvos Respublikos karinių vienetų, skirtų dalyvauti tarptautinėse operacijose, sudarymo, finansavimo ir parengimo tarptautinėms operacijoms tvarką nustato Lietuvos Respublikos Vyriausybė.
2. Šio Įstatymo nustatytais atvejais ir tvarka priėmus sprendimus dėl Lietuvos Respublikos dalyvavimo tarptautinėse operacijose, Lietuvos Respublikos kariniai vienetai krašto apsaugos ministro ar jo įgalioto kariuomenės vado įsakymu gali būti perduoti kitų valstybių arba Jungtinių Tautų, NATO ar Europos Sąjungos institucijų operaciniam vadovavimui ir valdymui.
3. Šio Įstatymo nustatytais atvejais ir tvarka priėmus sprendimus dėl Lietuvos Respublikos dalyvavimo tarptautinėse operacijose, Krašto apsaugos ministerija pagal kompetenciją gali sudaryti susitarimus su kitų valstybių ir tarptautinių organizacijų kompetentingomis institucijomis dėl Lietuvos Respublikos karių, civilių krašto apsaugos sistemos tarnautojų ar karinių vienetų dalyvavimo tarptautinėje operacijoje sąlygų. Tokie susitarimai sudaromi, jeigu juose nėra teisiškai privalomų įpareigojimų Lietuvos Respublikos Vyriausybei, kitoms ministerijoms ir Vyriausybės įstaigoms, jie neprieštarauja Lietuvos Respublikos įstatymams, kitiems teisės aktams ir tarptautiniams įsipareigojimams, taip pat jeigu šiems susitarimams vykdyti nereikia papildomų Lietuvos Respublikos valstybės biudžeto lėšų. Susitarimai pasirašomi krašto apsaugos ministro ar jo įgalioto asmens. Užsienio reikalų ministerija informuojama apie susitarimo sudarymą.
4. Pagal Lietuvos Respublikos tarptautinę sutartį ar susitarimą gali būti steigiami bendri su NATO, Europos Sąjungos ir Vakarų Europos Sąjungos bei kitomis valstybėmis kariniai vienetai, skirti dalyvauti tarptautinėse operacijose. Bendriems su užsienio valstybėmis kariniams vienetams priskirtų Lietuvos Respublikos karinių vienetų sudarymo, finansavimo ir parengimo tarptautinėms operacijoms tvarką nustato Lietuvos Respublikos tarptautinės sutartys ar susitarimai dėl šių vienetų steigimo ir Lietuvos Respublikos Vyriausybė.
5. Bendrų su užsienio valstybėmis karinių vienetų panaudojimo sąlygas ir jų operacinio vadovavimo bei valdymo tvarką, taip pat Lietuvos karių ir civilių krašto apsaugos sistemos tarnautojų skaičių šiuose vienetuose nustato Lietuvos Respublikos tarptautinės sutartys ar susitarimai dėl bendrų karinių vienetų steigimo.
6. Atlikti tarnybą tarptautinių operacijų kariniame vienete įstatymų ir kitų teisės aktų nustatyta tvarka skiriami profesinės karo tarnybos kariai, kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai, taip pat civiliai krašto apsaugos sistemos tarnautojai. Pagrindinį karinį parengtumą įgiję privalomosios karo tarnybos kariai tarptautinių operacijų kariniam vienetui gali būti priskirti jų mokymo ir rengimo tarptautinėms operacijoms tikslais.
7. Civilių krašto apsaugos sistemos tarnautojų tarnybos tarptautinių operacijų kariniuose vienetuose ir rengimosi šiai tarnybai sąlygas nustato krašto apsaugos ministras. Karių, krašto apsaugos sistemos valstybės tarnautojų, žvalgybos pareigūnų ir darbuotojų, dirbančių pagal darbo sutartis, dalyvaujančių tarptautinėje operacijoje, besirengiančių tarptautinei operacijai, tarptautinės operacijos vietovėje vykdančių tarnybinę užduotį, tarnybos apmokėjimą nustato Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas.
>>> 8. Kolektyvinės gynybos operacijoms vykdyti gali būti panaudojami visi Lietuvos Respublikos kariniai vienetai, netaikant jų sudarymui šio straipsnio [[5 dalyje]] numatytų sąlygų. Kitoms operacijoms vykdyti paprastai naudojami tik tarptautinių operacijų kariniai vienetai.
9. Ypatingais atvejais, kai gali kilti grėsmė Lietuvos karių ir civilių krašto apsaugos sistemos tarnautojų ar jų šeimos narių saugumui, siunčiamų atlikti tarnybą tarptautinėje operacijoje Lietuvos karių ir civilių krašto apsaugos sistemos tarnautojų asmens tapatybė gali būti užšifruojama Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka.
10. Lietuvos Respublikos karinių vienetų, dalyvaujančių tarptautinėse operacijose užsienyje, užduotims atlikti gali būti pasitelkti kalbos, religijos ar socialinio gyvenimo žinovai. Tokių asmenų paslaugų teikimo, atlyginimo už jas, jų aprūpinimo ir sutarties su jais sąlygas nustato Lietuvos Respublikos Vyriausybė. Vyriausybės nustatyta tvarka tokiems asmenims gali būti taikomos su užduočių padedant Lietuvos Respublikos kariniams vienetams atlikimu susijusios socialinės garantijos, kurios negali būti didesnės negu Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 77² straipsnyje, 67 straipsnio 6, 7, 8, 9, 10, 11, 12, 13 ir 14 dalyse nustatytos mutatis mutandis taikytinos garantijos.

Cited place: in the same article, shown above.

OLDER EDITION (2011-07-13) of the cited article:
4 straipsnis. Lietuvos Respublikos karinių vienetų dalyvavimo tarptautinėse operacijose
formos ir sąlygos
1. Lietuvos Respublikos karinių vienetų, skirtų dalyvauti tarptautinėse operacijose, sudarymo, finansavimo ir parengimo tarptautinėms operacijoms tvarką nustato Lietuvos  […]
2. Šio Įstatymo nustatytais atvejais ir tvarka priėmus sprendimus dėl Lietuvos Respublikos dalyvavimo tarptautinėse operacijose, Lietuvos Respublikos kariniai vienetai kr […]
3. Pagal Lietuvos Respublikos tarptautinę sutartį ar susitarimą gali būti steigiami bendri su NATO, Europos Sąjungos ir Vakarų Europos Sąjungos bei kitomis valstybėmis ka […]
4. Bendrų su užsienio valstybėmis karinių vienetų panaudojimo sąlygas ir jų operacinio vadovavimo bei valdymo tvarką, taip pat Lietuvos karių ir civilių krašto apsaugos s […]
5 dalies redakcija iki 2011-09-01
5. Atlikti tarnybą tarptautinių operacijų kariniame vienete įstatymų ir kitų teisės aktų nustatyta tvarka skiriami profesinės karo tarnybos kariai, kariai savanoriai, taip pat asmenys, atliekantys civilinę krašto apsaugos tarnybą. Pagrindinį karinį parengimą įgiję privalomosios karo tarnybos kariai tarptautinių operacijų kariniam vienetui gali būti priskirti jų mokymo ir rengimo tarptautinėms operacijoms tikslais.
5 dalies redakcija nuo 2011-09-01
5. Atlikti tarnybą tarptautinių operacijų kariniame vienete įstatymų ir kitų teisės aktų nustatyta tvarka skiriami profesinės karo tarnybos kariai, kariai savanoriai ir k […]
6. Lietuvos karių ir civilių krašto apsaugos sistemos tarnautojų tarnybos tarptautinių operacijų kariniuose vienetuose sąlygas nustato Lietuvos Respublikos Vyriausybė.
7. Kolektyvinės gynybos operacijoms vykdyti gali būti panaudojami visi Lietuvos Respublikos kariniai vienetai, netaikant jų sudarymui šio straipsnio 5 dalyje numatytų sąl […]
8. Ypatingais atvejais, kai gali kilti grėsmė Lietuvos karių ir civilių krašto apsaugos sistemos tarnautojų ar jų šeimos narių saugumui, siunčiamų atlikti tarnybą tarptau […]
9. Lietuvos Respublikos karinių vienetų, dalyvaujančių tarptautinėse operacijose užsienyje, užduotims atlikti gali būti pasitelkti kalbos, religijos ar socialinio gyvenim […]

OLDER EDITION (2011-07-13) of the citing provision (4 str. 8 d.):
7. Kolektyvinės gynybos operacijoms vykdyti gali būti panaudojami visi Lietuvos Respublikos kariniai vienetai, netaikant jų sudarymui šio straipsnio 5 dalyje numatytų sąlygų. Kitoms operacijoms vykdyti paprastai naudojami tik tarptautinių operacijų kariniai vienetai.

### 73330567d30f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalyje“ veda į  tarptautinių operacijų, pratybų ir kitų karinio bendradarbi 4 str. 5 d., bet tekstas, kuris ten buvo 2011-07-13 redakcijoje, dabar yra 4 str. 6 d.
Reference: „5 dalyje“ at 4 str. 8 d.

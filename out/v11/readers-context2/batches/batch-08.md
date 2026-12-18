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

## Lietuvos Respublikos finansinės apskaitos įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Didžioji knyga – suvestinis finansinės apskaitos registras, kuriame kaupiami duomenys iš kitų finansinės apskaitos registrų ir apskaičiuojami ataskaitinio laikotarpio pradžios ir pabaigos didžiosios knygos sąskaitų likučiai, jų padidėjimo ir sumažėjimo per ataskaitinį laikotarpį sumos.
2. Didžiosios knygos sąskaita (toliau – sąskaita) – informacijos apie ūkines operacijas grupavimo straipsnis, pagal kurį subjekto pasirinktu arba teisės aktuose, reglamentuojančiuose finansinės apskaitos tvarkymo reikalavimus, nustatytu detalumu finansinės apskaitos registruose kaupiama ir grupuojama informacija subjekto turtui, nuosavam kapitalui arba grynajam turtui, finansavimo sumoms, įsipareigojimams, pajamoms ir sąnaudoms nustatyti.
3. Didžiosios knygos sąskaitų planas (toliau – sąskaitų planas) – subjekto naudojamų sąskaitų sąrašas.
4. Dvejybinis įrašas – finansinės apskaitos registro įrašas, kai tos pačios ūkinės operacijos vertė įrašoma į vieną sąskaitą (sąskaitas), o jai lygi priešinga suma – į kitą (kitas) sąskaitą (sąskaitas).
5. Finansinė apskaita (toliau – apskaita) – ūkinių operacijų pagrindimo, vertinimo, registravimo sistema, skirta gauti finansinei informacijai, reikalingai finansinių ataskaitų rinkiniui (toliau – finansinės ataskaitos), mokesčių deklaracijoms ir kitoms ataskaitoms, kuriose pateikiama finansinė informacija (toliau kartu – ataskaitos), parengti ir (arba) informacijos vartotojų ekonominiams sprendimams priimti.
6. Finansinės apskaitos dokumentas (toliau – apskaitos dokumentas) – ūkinę operaciją patvirtinanti tekstinė informacija, nepaisant jos parengimo ar pateikimo būdo, formos ir laikmenos.
7. Finansinės apskaitos informacinė sistema (toliau – apskaitos informacinė sistema) – veiklos valdymo informacinė sistema, skirta apskaitai tvarkyti ir (arba) ataskaitoms rengti, neįskaitant kompiuterio programų paketuose esančių skaičiuoklių.
8. Finansinės apskaitos registras (toliau – apskaitos registras) – remiantis apskaitos dokumentais parengta ūkinių operacijų suvestinė, kurioje užregistruoti ir (arba) apibendrinti ūkinių operacijų duomenys, nepaisant jos sudarymo būdo, formos ir laikmenos.
9. Inventorizacija – turto ir įsipareigojimų patikrinimas ir jų faktinių likučių palyginimas su apskaitos registrų duomenimis.
10. Įsipareigojimas – prievolė, atsirandanti dėl atliktų ūkinių operacijų, už kurias subjektas privalo arba privalės ateityje atsiskaityti turtu arba paslaugomis ir kurių dydį galima objektyviai nustatyti.
11. Nuosavas kapitalas – subjekto turto dalis, liekanti iš viso turto atėmus įsipareigojimus.
12. Paprastasis įrašas – įrašas apskaitos registre, kai nedaromas dvejybinis įrašas.
13. Subjekto vadovas:
1) juridinio asmens vadovas arba jo administracijos vadovas;
2) išteklių, mokesčių fondą ar fondų fondą administruojančio (jį tvarkančio) subjekto vadovas;
3) subjekto, kuris neturi vadovo, savininkas arba mažosios bendrijos atstovas;
4) kolektyvinio investavimo subjektą ar pensijų fondą valdančios valdymo įmonės vadovas;
5) ūkinės bendrijos tikrasis narys, paskirtas atlikti Lietuvos Respublikos civilinio kodekso 2.82 straipsnio 3 dalyje nurodytas valdymo organo pareigas;
6) asociacijos, labdaros ir paramos fondo valdymo organo narys, paskirtas atlikti Civilinio kodekso 2.82 straipsnio 3 dalyje nurodytas valdymo organo pareigas.
14. Supaprastinta finansinė apskaita (toliau – supaprastinta apskaita) – apskaita, tvarkoma darant paprastąjį įrašą.
15. Tarptautiniai finansinės atskaitomybės standartai – tarptautiniai apskaitos standartai, kaip jie apibrėžti Reglamente (EB) Nr. 1606/2002.
16. Tarptautiniai viešojo sektoriaus apskaitos standartai – Tarptautinės buhalterių federacijos Viešojo sektoriaus apskaitos standartų valdybos patvirtinti viešojo sektoriaus subjektų ūkinių operacijų registravimo apskaitoje ir finansinių ataskaitų parengimo principai.
17. Turtas – vertybės, kurias valdo ir naudoja ir (arba) kuriomis disponuoja subjektas ir kurias naudojant tikimasi gauti ekonominės naudos.
18. Ūkinė operacija – subjekto veikla arba nuo subjekto priklausantis ar nepriklausantis įvykis, keičiantis turto ir (arba) nuosavo kapitalo arba grynojo turto, finansavimo sumų, įsipareigojimų, pajamų ir sąnaudų dydį ir (arba) struktūrą.
19. Vadovaujamos pareigos – juridinio asmens valdymo ir priežiūros organų narių pareigos ir darbuotojų, turinčių įgaliojimus duoti pavaldiems asmenims nurodymus, priimti reikšmingus sprendimus, susijusius su juridinio asmens valdymu ir veikla, pareigos.
20. Veiklos valdymo informacinė sistema – visuma organizacinių, techninių ir programinių priemonių, skirtų subjekto vykdomos veiklos procesams koordinuoti, automatizuoti ir efektyvinti bei su šiais procesais susijusiai informacijai kaupti ir apdoroti.
21. Vidaus kontrolė – visuma subjekto nusistatytų kontrolės priemonių, kuriomis užtikrinamas bent šių apskaitai keliamų reikalavimų laikymasis:
1) laiku ir teisingai parengti apskaitos dokumentus;
2) laiku ir teisingai užregistruoti ūkines operacijas;
3) apsaugoti prieigas prie apskaitos informacinių sistemų ir apskaitos registrų;
4) faktiniais turto ir įsipareigojimų likučiais pagrįsti apskaitos registrų duomenis;
5) saugoti apskaitos dokumentus ir apskaitos registrus, o juos praradus arba sugadinus – atkurti.
>>> 22. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos įmonių atskaitomybės įstatyme, Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatyme, Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatyme, Lietuvos Respublikos dokumentų ir archyvų įstatyme, Lietuvos Respublikos pridėtinės vertės mokesčio įstatyme, Lietuvos Respublikos pelno mokesčio įstatyme, Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme, Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatyme, Lietuvos Respublikos pensijų kaupimo įstatyme, Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme, Lietuvos Respublikos ūkininko ūkio įstatyme, Lietuvos Respublikos viešųjų pirkimų įstatyme ir Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatyme.
23. Kai šiame įstatyme teikiamos nuorodos į tarptautinius finansinės atskaitomybės standartus, Lietuvos finansinės atskaitomybės standartus, viešojo sektoriaus apskaitos ir finansinės atskaitomybės standartus, vartojama sąvoka „standartai“.

### d918308c9645
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2003-01-01; nebegalioja nuo 2024-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.132D0D75309C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos finansinės apskaitos įstatymas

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
Adopted / register number of the citing law: Lietuvos Respublikos tarptautinių operacijų, pratybų ir kitų karinio bendradarbiavimo renginių įstatymas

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
The official page marks 6 as repealed from 2026-01-01.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
9 straipsnis. Bendrovės filialas
1. Bendrovė turi teisę steigti filialus. Jie steigiami bendrovės valdybos sprendimu. Bendrovės filialų skaičius neribojamas.
2. Filialas yra bendrovės padalinys, turintis atskirą buveinę. Filialas nėra juridinis asmuo ir naudojasi bendrovės, kaip juridinio asmens, vardu. Jis veikia pagal bendrovės įstatus ir valdybos suteiktus įgaliojimus, kurie turi būti nurodyti filialo nuostatuose.
3. Bendrovės filialo turtas apskaitomas bendrovės balanse ir atskirame filialo balanse.
>>> 4. Bendrovės filialai registruojami Įmonių rejestro įstatymo nustatyta tvarka.

### b8cc20cd2ed9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių rejestro įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1990-08-01; nebegalioja nuo 2004-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4DB025875E14). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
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
8. Šio straipsnio 7 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo penkių šimtų penkiasdešimt iki vieno tūkstančio dviejų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo vieno tūkstančio dviejų šimtų iki dviejų tūkstančių trijų šimtų eurų.

### a0e2907ede7e
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 256
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos žemės įstatymas
Citing article, long: the part in question whole, the rest shortened:
40 straipsnis. Žemės sklypų formavimo ir pertvarkymo projektai
1. Žemės sklypų formavimo ir pertvarkymo projektai rengiami, kai:
1) pagal detaliajame plane (arba vietovės lygmens bendrajame plane, kuriame nustatytas detaliųjų planų teritorijos naudojimo reglamentas), numatančiame tik žemės sklypų f […]
2) keičiama pagrindinė žemės sklypo naudojimo paskirtis ir (ar) būdas, jeigu tai neprieštarauja savivaldybės ar jos dalies bendrajam planui, išskyrus įstatymų nustatytus  […]
3) formuojami žemės sklypai esamiems statiniams ir įrenginiams eksploatuoti pagal Nekilnojamojo turto kadastro informacinėje sistemoje įrašytą jų tiesioginę paskirtį;
4) žemės sklypai padalijami, atidalijami, sujungiami ar perdalijami, išskyrus atvejus, kai tai draudžia įstatymai ar kiti teisės aktai, ir šio straipsnio 11 ir 15 dalyse  […]
5) formuojami valstybinės žemės sklypai esamoms susisiekimo komunikacijoms, aikštėms ir kitoms viešosioms erdvėms, kapinėms, paplūdimiams, parkams, skverams ir kitiems že […]
6) įsiterpęs valstybinės žemės plotas Vyriausybės nustatyta tvarka ir atvejais sujungiamas su besiribojančiu žemės sklypu, jeigu laisvoje valstybinėje žemėje negalima suf […]
7) suformuojami nauji valstybinės žemės sklypai, išskyrus atvejus, kai sklypai formuojami Žemės reformos įstatyme nustatyta tvarka rengiant žemės reformos žemėtvarkos pro […]
8) nustatomi servitutai keičiant ar nustatant papildomus žemės sklypo formavimo ir pertvarkymo projekto sprendinius arba žemės sklypuose, suformuotuose pagal kitus žemės  […]
2. Žemės sklypų formavimo ir pertvarkymo projektų rengimą organizuoja savivaldybės administracijos direktorius.
>>> 3. Teisę inicijuoti žemės sklypų formavimo ir pertvarkymo projektų rengimą turi valstybinės žemės patikėtiniai, Nacionalinė žemės tarnyba šio įstatymo 22 straipsnio 2 dalies 8 punkte nustatytu atveju, ypatingos valstybinės svarbos projektą įgyvendinanti institucija ar jos įgaliotas Žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymo 3 straipsnio 3 dalyje nurodytas subjektas Žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymo [[4 straipsnio 22 dalyje]] nustatytu atveju, statinių, prie kurių formuojami žemės sklypai, savininkai, pastatų bendrojo naudojimo objektų valdytojai, privačios žemės savininkai arba valstybinės žemės naudotojai, valstybės ar savivaldybių institucijos ir kiti asmenys, pageidaujantys ir turintys teisę įsigyti nuosavybėn ar nuomoti valstybinės žemės sklypus be aukciono arba juos valdyti patikėjimo teise.
4. Asmenys, turintys teisę inicijuoti žemės sklypų formavimo ir pertvarkymo projektų rengimą, prašymus leisti rengti žemės sklypų formavimo ir pertvarkymo projektus patei […]
5. Jeigu per žemės sklypų formavimo ir pertvarkymo projektų rengimą ir įgyvendinimą reglamentuojančiuose teisės aktuose nustatytus terminus žemės sklypų formavimo ir pert […]
6. Žemės sklypų formavimo ir pertvarkymo projekto suderinimai galioja nuo sprendimo pradėti rengti žemės sklypų formavimo ir pertvarkymo projektą priėmimo dienos, viso pr […]
7. Žemės sklypų formavimo ir pertvarkymo projektų finansavimo, rengimo, derinimo, visuomenės informavimo ir šių projektų tikrinimo ir tvirtinimo, keitimo ir koregavimo tv […]
8. Formuojant arba pertvarkant žemės sklypus, laikomasi šių reikalavimų:
1) prie statinio ar įrenginio formuojamas tik vienas žemės sklypas, reikalingas statiniui ar įrenginiui eksploatuoti pagal Nekilnojamojo turto kadastro informacinėje sist […]
2) kaip atskiras žemės sklypas neformuojami žemės plotai, kuriuos užima elektros linijų stulpai ir kiti inžinerinės infrastruktūros objektai, kuriems aptarnauti reikaling […]
3) žemės sklypai perdalijami, kai keičiant bendrą ribą tarp gretimų žemės sklypų negalima formuoti racionalaus dydžio atidalijamo žemės sklypo.
9. Žemės sklypų formavimo ar pertvarkymo projektas svarstomas ir tvirtinamas šia tvarka:
1) parengtam projektui turi raštu pritarti projekto rengimą inicijavę asmenys, žemės sklypo savininkai;
2) apie projekto rengimą visuomenė informuojama Žemės sklypų formavimo ir pertvarkymo projektų rengimo taisyklėse nustatyta tvarka;
3) projektas turi būti suderintas Žemės sklypų formavimo ir pertvarkymo projektų rengimo taisyklėse nustatyta tvarka;
4) suderintus ir Nacionalinės žemės tarnybos patikrintus žemės sklypų formavimo ir pertvarkymo projektus tvirtina meras ar jo įgaliotas savivaldybės administracijos direk […]
10. Patvirtinus žemės sklypų formavimo ir pertvarkymo projektą, Nekilnojamojo turto kadastro įstatyme nustatyta tvarka atliekami kadastriniai matavimai.
11. Du bendrą ribą turintys žemės sklypai gali būti perdalijami nerengiant žemės sklypų formavimo ir pertvarkymo projekto, kai tai neprieštarauja teritorijų planavimo dok […]
12. Pagal žemės sklypų formavimo ir pertvarkymo projektą suformuoti žemės sklypai, daiktinės teisės į juos, šių teisių suvaržymai ir įstatymų nustatyti juridiniai faktai  […]
13. Žemės sklypų formavimo ir pertvarkymo projektai keičiami, kai projekto iniciatorius (-iai) pageidauja pakeisti projekto sprendinius visoje pagal projektą suplanuotoje […]
14. Žemės sklypų formavimo ir pertvarkymo projektai gali būti koreguojami keičiant ir (ar) nustatant papildomus sprendinius pagal šiuos projektus suplanuotų teritorijų da […]
15. Žemės sklypų formavimo ir pertvarkymo projektai nerengiami:
1) teritorijoms (išskyrus laisvųjų ekonominių zonų ar pramonės parkų teritorijas), kurios patenka į detaliaisiais planais (arba vietovės lygmens bendraisiais planais, kur […]
2) siekiant padalyti, atidalyti ar perdalyti žemės sklypus naujų statinių statybai, kai Teritorijų planavimo įstatyme nustatytais atvejais turi būti rengiami detalieji pl […]

Cited law (Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas), 4 straipsnis today:
4 straipsnis. Žemės paėmimo visuomenės poreikiams inicijavimas
1. Kai ketinama žemę paimti visuomenės poreikiams šio įstatymo 3 straipsnio 1 dalies 1 punkte nustatytu atveju, projektą įgyvendinanti institucija kreipiasi į Vyriausybę  […]
2. Vyriausybė išnagrinėja prašymą bei pateiktus dokumentus ir nustato, ar prašymas atitinka šio įstatymo reikalavimus. Jeigu prašymas atitinka šio įstatymo reikalavimus,  […]
1) žemės sklypo (sklypų) savininkas (savininkai) neturi teisės perleisti, įkeisti ar kitaip suvaržyti daiktinių teisių į specialiajame plane nurodytą (nurodytus) žemės sk […]
2) specialiajame plane nurodytame (nurodytuose) žemės sklype (sklypuose) gali būti atliekami statybiniai tyrimai. Žemės savininkas (savininkai) ir (ar) kitas naudotojas ( […]
2^1. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir (ar) pradėti žemės paėmimo visuomenės poreikiams procedūrą, žemės sklypo (sklypų) savininkas (savin […]
2^2. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir (ar) pradėti žemės paėmimo visuomenės poreikiams procedūrą, projektą įgyvendinanti institucija ar j […]
3. Kai įgyvendinamas karinės infrastruktūros pritaikymo ir (ar) sukūrimo ypatingos valstybinės svarbos projektas, žemės paėmimo visuomenės poreikiams procedūros pradžia y […]
4. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir pradėti žemės paėmimo visuomenės poreikiams procedūrą ar Vyriausybės nutarimui dėl karinės infrastruk […]
5. Projektą įgyvendinanti institucija apie įsigaliojusį Vyriausybės nutarimą pradėti žemės paėmimo visuomenės poreikiams procedūrą arba Vyriausybės nutarimą dėl karinės i […]
5^1. Iki žemės paėmimo visuomenės poreikiams projekto patvirtinimo dienos projektą įgyvendinanti institucija inicijuoja kadastrinius matavimus tų planuojamų paimti visuom […]
6. Nuo to momento, kai žemės savininkui ir (ar) kitam naudotojui šio straipsnio 4 dalyje nustatyta tvarka yra pranešta apie Vyriausybės nutarimo pradėti žemės paėmimo vis […]
7. Šio straipsnio 1 dalyje nurodytas specialusis planas gali būti keičiamas arba koreguojamas Teritorijų planavimo įstatyme, specialiojo teritorijų planavimo dokumentų re […]

### 14c3f3bb1d86
Tool says: the cited place does not exist in the other law.
Details: „4 straipsnio 22 dalyje“ → Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus  4 str. 22 d.
Reference: „4 straipsnio 22 dalyje“ at 40 str. 3 d.
Adopted / register number of the citing law: Lietuvos Respublikos žemės įstatymas

---

## Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas
Citing article, whole:
7 straipsnis. Litų (eurų) perskaičiavimas į eurus (litus) ir apvalinimas
1. Perskaičiuojant litus į eurus ir eurus į litus, taikomos Reglamento 4 ir 5 straipsniuose nustatytos perskaičiavimo ir apvalinimo taisyklės.
2. Kai pinigų sumos litais perskaičiuojamos į eurus ar pinigų sumos eurais perskaičiuojamos į litus, išskyrus šiame straipsnyje numatytas išimtis, taikomas perskaičiavimo kursas ir apvalinimas atliekamas pagal matematines skaičių apvalinimo taisykles: jeigu po paskutinio skaitmens, iki kurio apvalinama, skaitmuo yra 5 arba didesnis negu 5, prie paskutinio skaitmens yra pridedamas vienetas, jeigu skaitmuo po paskutinio skaitmens, iki kurio apvalinama, yra mažesnis negu 5, paskutinis skaitmuo lieka nepakitęs.
3. Tais atvejais, kai dokumentai, kurių pagrindu turi būti atliekami mokėjimai, mokėjimą atliekančiam asmeniui yra pateikti anksčiau negu šio įstatymo penktajame skirsnyje nurodyti terminai, kurių metu kainos ir mokėtinos sumos nurodomos tiek litais, tiek eurais, šioje dalyje nurodytus litų perskaičiavimo į eurus veiksmus atlieka mokėjimą atliekantis asmuo.
>>> 4. Lietuvos Respublikos administracinių teisės pažeidimų kodekso, Lietuvos Respublikos administracinių bylų teisenos įstatymo ir kitų įstatymų nustatyta tvarka paskirtos piniginės baudos ar nustatytos piniginės prievolės po litų perskaičiavimo į eurus apvalinamos vieno euro tikslumu visais atvejais paliekant perskaičiuotą skaičių eurais nepakitusį.
5. Tarifai, įkainiai, komisiniai užmokesčiai ir kiti litais (eurais) išreikšti dydžiai, kuriuos reikia perskaičiuoti į eurus (litus), perskaičiuojami ir išreiškiami eurais (litais) tiek pat skaitmenų po kablelio tikslumu, kaip jie buvo išreikšti litais (eurais). Valstybės ir savivaldybių institucijos teisės aktų nustatyta tvarka ar šalys – tarpusavio susitarimu gali taikyti tikslesnius išraiškos būdus. Apvalinama iki 2 skaitmenų po kablelio tik apskaičiavus galutinę pinigų sumą.
6. Perskaičiuojant prekių (paslaugų) vieneto kainą, vertė eurais nurodoma tokiu pačiu skaičiumi skaitmenų po kablelio kaip vieneto kaina litais.
7. Skaitmeninės reikšmės apvalinimui teisės aktuose taikomos šio straipsnio, šio įstatymo 31 ir 32 straipsnių nuostatos.

### abeaec385809
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
>>> Šio straipsnio [[2 dalyje]] numatytas pažeidimas, padarytas pakartotinai, užtraukia baudą nuo vieno tūkstančio aštuonių šimtų iki trijų tūkstančių keturių šimtų eurų.

Cited place: in the same article, shown above.

### 9e4588eee2ee
Tool says: the cited place does not exist in the same law.
Details: „2 dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 94 str. 2 d.
Reference: „2 dalyje“ at 94 str. 3 d.
COMPLETE list of the article numbers printed on the official page of the cited law (139), read to the end; 94 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12^1, 12^2, 12^3, 12^4, 12^5, 13, 14, 15, 15^1, 16, 17, 18, 19, 19^1, 19^2, 19^3, 19^4, 20, 20^1, 21, 22, 23, 23^1, 23^2, 23^3, 23^4, 24, 25, 26, 27, 28, 29, 30, 31, 32, 32^1, 32^2, 32^3, 33, 34, 35, 36, 37, 38, 39, 40, 40^1, 41, 42, 43, 44, 45, 46, 47, 48, 50, 51, 53, 53^1, 53^2, 53^3, 55, 55^1, 56, 57, 58^1, 63, 64, 65, 73, 75, 76, 77, 81, 85, 85^1, 87, 87^1, 89, 91, 93^1, 94^1, 95, 95^2, 97, 99, 100, 100^1, 100^2, 101, 102^2, 102^3, 105, 107, 108^1, 108^2, 108^3, 108^4, 109, 109^1, 110, 110^1, 110^2, 110^3, 110^4, 111, 113, 114, 115, 118^1, 118^2, 122^1, 122^2, 122^3, 122^4, 122^5, 122^6, 122^7, 123^1, 124, 125, 125^1, 126, 128, 128^1, 129, 130
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Lietuvos Respublikos sveikatos priežiūros įstaigų įstatymas
Citing article, whole:
37 straipsnis. Viešosios įstaigos likvidavimas
1. Viešosios įstaigos likvidavimo pagrindas gali būti:
1) pasibaigęs įstatuose nustatytas įstaigos veikimo laikas;
2) steigėjo (steigėjų) sprendimas likviduoti viešąją įstaigą, priimtas įstatymų ir įstaigos įstatų nustatyta tvarka;
3) teismo sprendimas likviduoti viešąją įstaigą už įstatymų nustatytus teisės pažeidimus.
2. Institucija, nutarusi likviduoti įstaigą, skiria likvidatorių, nustato likvidavimo terminus, inventorizacijos ir turto perėmimo tvarką. Nuo likvidatoriaus paskyrimo dienos įstaigos vadovas ir kolegialūs organai netenka įgaliojimų, jų funkcijas atlieka likvidatorius.
3. Likviduojamos viešosios įstaigos dokumentai saugomi Archyvų įstatymo nustatyta tvarka.
>>> 4. Likviduojant įstaigą, jos darbuotojai atleidžiami Darbo sutarties įstatymo nustatyta tvarka.
5. Sudarius viešosios įstaigos likvidavimo aktą, apie įstaigos likvidavimą viešai skelbiama du kartus ne mažesniu kaip vieno mėnesio intervalu.
6. Likęs turtas perduodamas steigėjams įstatuose nustatyta tvarka.

### 1547fe5a6cea
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo sutarties įstatymas; būsena – negalioja; priimtas 1991-11-28; įsigaliojo 1992-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2CE9084B15DA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos priežiūros įstaigų įstatymas

---

## Lietuvos Respublikos veterinarinių vaistų įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Aprašinis veterinarinis vaistas – veterinarijos vaistinėje pagal vaistinio preparato ar veterinarinio vaisto gamybos procesų aprašą ir (ar) farmakopėjos nuostatas gami […]
2. Didmeninė veterinarinių vaistų prekyba – sąvoka atitinka Reglamento (ES) 2019/6 4 straipsnio 36 punkte apibrėžtą sąvoką „didmeninis platinimas“.
3. Ekstemporalusis veterinarinis vaistas – aprašinis arba kartinis veterinarinis vaistas.
4. Ikiklinikinis veterinarinio vaisto tyrimas – sąvoka atitinka Reglamento (ES) 2019/6 4 straipsnio 18 punkte apibrėžtą sąvoką „ikiklinikinis tyrimas“.
5. Kartinis veterinarinis vaistas – veterinarijos vaistinėje pagal veterinarinį receptą gaminamas veterinarinis vaistas, skirtas konkrečiam gyvūnui arba nedidelei gyvūnų  […]
6. Klinikinis veterinarinio vaisto tyrimas – sąvoka atitinka Reglamento (ES) 2019/6 4 straipsnio 17 punkte apibrėžtą sąvoką „klinikinis tyrimas“.
7. Lietuvos Respublikos veterinarinių vaistų registras (toliau – Registras) – valstybės registras, kuriame registruojami veterinariniai vaistai ir tvarkomi jų duomenys.
8. Mažmeninė veterinarinių vaistų prekyba – veterinarinių vaistų pardavimas veterinarijos vaistinėje.
9. Veterinarijos paslauga – už mokestį arba neatlygintinai gyvūnų laikytojui veterinarijos paslaugų teikėjo teikiama paslauga: konsultacija gyvūnų gerovės ir sveikatos kl […]
10. Veterinarijos paslaugų teikėjas – fizinis asmuo arba juridinis asmuo, kita organizacija ar jų padalinys, turintys teisę teikti veterinarijos paslaugas.
11. Veterinarijos vaistinė – vieta, kurioje veterinarinės farmacijos ūkio subjektas vykdo mažmeninę veterinarinių vaistų prekybą ir (ar) ekstemporaliųjų veterinarinių vai […]
12. Veterinarijos vaistinių prekės – gyvūnų sveikatai stiprinti ir išsaugoti, gyvūnams prižiūrėti skirtos prekės, taip pat biocidiniai produktai ir pašarai, kuriais galim […]
13. Veterinarinės farmacijos kvalifikuotas asmuo – fizinis asmuo, turintis veterinarinės farmacijos kvalifikuoto asmens licenciją ir veterinarinių vaistų gamybos, importo […]
14. Veterinarinės farmacijos paslauga – paslauga, apimanti nereceptinių veterinarinių vaistų parinkimą ir pardavimą bei veterinarinių vaistų pagal veterinarinius receptus […]
15. Veterinarinės farmacijos specialistas – veterinarijos vaistinės veiklos licencijos arba didmeninės veterinarinių vaistų prekybos licencijos turėtojo darbuotojas, turi […]
16. Veterinarinės farmacijos ūkio subjektas – fizinis asmuo arba juridinis asmuo, kita organizacija ar jų padalinys, turintys teisę vykdyti veterinarinių vaistų gamybą, i […]
17. Veterinarinės farmacijos vadovas – fizinis asmuo, turintis veterinarinės farmacijos vadovo licenciją ir didmeninės veterinarinių vaistų prekybos ar veterinarijos vais […]
18. Veterinarinės farmacijos veikla – veikla, apimanti:
1) veterinarinių vaistų, veikliųjų medžiagų gamybą, kokybės kontrolę, importą, eksportą;
2) didmeninę veterinarinių vaistų prekybą, veikliųjų medžiagų platinimą;
3) veterinarinių vaistų lygiagrečią prekybą;
4) mažmeninę veterinarinių vaistų prekybą;
5) veterinarinės farmacijos paslaugų teikimą;
6) veterinarinės farmacijos vadovo ir veterinarinės farmacijos kvalifikuoto asmens veiklą;
7) ekstemporaliųjų veterinarinių vaistų gamybą ir kokybės kontrolę.
19. Veterinarinės farmacinės atliekos – nekokybiški, pasibaigusio tinkamumo naudoti laiko, konfiskuoti, surinkti veterinarijos vaistinėse iš gyvūnų laikytojų, falsifikuot […]
20. Veterinarinio vaisto lygiagreti prekyba – kitoje Europos Sąjungos valstybėje narėje registruoto veterinarinio vaisto, kurio kilmė yra tapati Lietuvos Respublikoje jau […]
21. Veterinarinio vaisto registracija – veterinariniam vaistui registruoti pateiktų duomenų, informacijos, dokumentų ir (ar) jų kopijų įvertinimas, sprendimo registruoti  […]
22. Veterinarinio vaisto registracijos numeris – veterinarinio vaisto atpažinimo numeris, suteikiamas įtraukiant veterinarinį vaistą į Lietuvos Respublikos veterinarinių  […]
23. Veterinarinio vaisto registruotojas – fizinis asmuo arba juridinis asmuo, kita organizacija ar jų padalinys, kurio vardu pagal teisės aktų reikalavimus registruotas v […]
24. Veterinarinių vaistų tiekimas rinkai – veterinarinių vaistų pardavimas, laikymas turint tikslą parduoti, siūlymas parduoti ar kitaip perduoti tretiesiems asmenims atl […]
>>> 25. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos farmacijos įstatyme, Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatyme, Lietuvos Respublikos mokslo ir studijų įstatyme, Lietuvos Respublikos veterinarijos įstatyme, 2012 m. gegužės 22 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 528/2012 dėl biocidinių produktų tiekimo rinkai ir jų naudojimo, 2016 m. kovo 9 d. Europos Parlamento ir Tarybos reglamente (ES) 2016/429 dėl užkrečiamųjų gyvūnų ligų, kuriuo iš dalies keičiami ir panaikinami tam tikri gyvūnų sveikatos srities aktai („Gyvūnų sveikatos teisės aktas“), ir Reglamente (ES) 2019/6.
ANTRASIS SKIRSNIS
VETERINARINIŲ VAISTŲ REGISTRACIJA, TIEKIMAS RINKAI IR REKLAMA

### x8dfff2ca66c
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2016-03-09, key: ['EU', 'reglament', '2016/429'], issuer: rinkai ir jų naudojimo, dates: {'2016-03-09': 1, '2016-03-29': 1}
Adopted / register number of the citing law: Lietuvos Respublikos veterinarinių vaistų įstatymas

---

## Dėl amnestijos
Citing article, whole:
6 straipsnis.
¶1 Amnestija netaikoma:
1) asmenims, nuteistiems pagal Lietuvos Respublikos įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems buvo taikytas 1990 m. gegužės 8 d. Lietuvos Respublikos įstatymas „Dėl amnestijos atstačius nepriklausomą Lietuvos valstybę“ arba 1993 m. birželio 15 d. Lietuvos Respublikos įstatymas „Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą“, arba suteikta malonė;
3) asmenims, kuriems mirties bausmė pakeista laisvės atėmimu iki gyvos galvos, ir asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų įstatymas amnestijos nenumato;
4) asmenims, kurie, neatlikę viso teismo paskirtojo bausmės laiko, buvo anksčiau atleisti lygtinai nuo bausmės prieš terminą arba lygtinai paleisti iš laisvės atėmimo vietų ir vėl padarė tyčinį nusikaltimą paskutiniosios neatliktosios bausmės dalies metu;
>>> 5) asmenims, nuteistiems už valstybės išdavimą (Baudžiamojo kodekso 62 straipsnis); šnipinėjimą (Baudžiamojo kodekso 63 straipsnis); kėsinimąsi į Lietuvos Respublikos Prezidento, Seimo nario, Ministro Pirmininko, ministro arba kito pareigūno gyvybę (Baudžiamojo kodekso 64 straipsnis); kėsinimąsi į užsienio valstybės atstovo gyvybę (Baudžiamojo kodekso 65 straipsnis); diversiją (Baudžiamojo kodekso 66 straipsnis); kenkimą (Baudžiamojo kodekso 67 straipsnis); viešus raginimus smurtu pažeisti Lietuvos Respublikos suverenitetą (Baudžiamojo kodekso 68 straipsnis); karo kurstymą (Baudžiamojo kodekso 69 straipsnis); antivalstybinių organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo kodekso 70 straipsnis); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); vengimą eilinio šaukimo į tikrąją krašto apsaugos tarnybą (Baudžiamojo kodekso 79 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 3 ir 4 dalys]]); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamo susivienijimo organizavimą, vadovavimą ar dalyvavimą jame (Baudžiamojo kodekso 227^1 straipsnis); asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 3 dalis); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnis]]); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnis); operacijų su pinigais ir vertybiniais popieriais taisyklių pažeidimą (Baudžiamojo kodekso 329 straipsnis) bei už nusikaltimus, padarytus laisvės atėmimo vietose.

### 6f6d4a0c6272
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 3 ir 4 dalys“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 3aa2ac4c8744
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

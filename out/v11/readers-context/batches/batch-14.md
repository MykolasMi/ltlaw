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

## Lietuvos Respublikos nekilnojamojo turto kadastro įstatymas
Citing article, whole:
12 straipsnis. Nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ir jų pakeitimo teisiniai pagrindai
1. Atskiru nekilnojamojo turto kadastro objektu formuojamo nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ir jų pakeitimo dokumentai yra:
1) valstybės valdžios ar valdymo institucijos sprendimas;
2) teismo sprendimas, nutartis, nutarimas, nuosprendis;
3) rašytiniai sandoriai;
4) kitų valstybės kadastrų ir registrų duomenys, informacija, kadastrams ir registrams pateikti dokumentai;
5) kiti įstatymų ir Vyriausybės nustatyti dokumentai.
2. Kartu su prašymu įrašyti nekilnojamojo daikto kadastro duomenis į nekilnojamojo turto kadastrą ar juos pakeisti Kadastro tvarkytojui turi būti pateikti šio straipsnio 1 dalyje nurodyti dokumentai dėl nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ar jų pakeitimo ir Kadastro tvarkytojo suderinta (kai suderinti privaloma) nekilnojamojo daikto kadastro duomenų byla. Dokumentų dėl nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ar jų pakeitimo pateikti nereikia šio straipsnio 3 dalyje nurodytu atveju, o nekilnojamojo daikto kadastro duomenų bylos – šio straipsnio 4 dalyje nurodytais atvejais.
3. Kai prašoma Nekilnojamojo turto kadastre pakeisti nekilnojamojo daikto kadastro duomenis dėl skirtingo tikslumo kadastrinių matavimų arba dėl matininko neteisingai nustatytų nekilnojamojo daikto kadastro duomenų, Kadastro tvarkytojas šiuos duomenis pakeičia pagal Kadastro tvarkytojo suderintą (kai suderinti privaloma) nekilnojamojo daikto kadastro duomenų bylą Kadastro nuostatų nustatyta tvarka. Kadastro tvarkytojas informaciją apie matininko galimai padarytus veiklos pažeidimus Vyriausybės nustatyta tvarka teikia matininkų veiklos priežiūrą atliekančiai Nacionalinei žemės tarnybai.
4. Kai prašoma nekilnojamojo turto kadastre įrašyti ir (ar) pakeisti pagrindinę žemės naudojimo paskirtį ir (ar) žemės sklypo naudojimo būdą, Kadastro tvarkytojas šiuos duomenis įrašo ir (ar) pakeičia pagal pateiktą šio straipsnio 1 dalyje nurodytą dokumentą.
>>> 5. Kadastro tvarkytojui pateikiamų dokumentų sąrašą, kai yra prašoma įrašyti į nekilnojamojo turto kadastrą duomenis apie statinius, kurie buvo įgyti ar pastatyti iki 1991 m. liepos 25 d., nustato Vyriausybė.

### x26d5dc5f22b
Tool says: a time limit had passed before the law was adopted.
Details: terminas 1991-07-25 ankstesnis už priėmimo datą 2000-06-27 | limit: 1991-07-25, adopted: 2000-06-27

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

### 1e52d44501d8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Seimo rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Lietuvos Respublikos policijos rėmėjų įstatymas
Citing article, whole:
7 straipsnis. Priėmimas į policijos rėmėjus
1. Policijos rėmėju gali būti ne jaunesnis kaip 16 metų lietuvių kalbą mokantis Lietuvos Respublikos pilietis ar Lietuvos Respublikoje nuolat gyvenantis kitos Europos Sąjungos valstybės narės pilietis, turintis ne žemesnį kaip vidurinį išsilavinimą, pagal asmenines ir moralines savybes tinkantys būti policijos rėmėjais. Lietuvos Respublikoje nuolat gyvenantis kitos Europos Sąjungos valstybės narės pilietis yra asmuo, kuris yra deklaravęs gyvenamąją vietą Lietuvos Respublikoje ir kurio duomenys apie gyvenamąją vietą Lietuvos Respublikoje įrašyti Lietuvos Respublikos gyventojų registre.
2. Norintis tapti policijos rėmėju asmuo pateikia prašymą policijos įstaigos ar jos struktūrinio padalinio vadovui. Prašyme jis įsipareigoja vykdyti šiame įstatyme nustatytus policijos rėmėjui keliamus reikalavimus. Lietuvos šaulių sąjungos, kitų asociacijų, kurių įstatuose viena iš funkcijų numatyta teisės pažeidimų prevencija, vadovai gali pateikti rekomenduojamų būti policijos rėmėjais asmenų sąrašus kartu su sąraše esančių asmenų prašymais tapti policijos rėmėjais.
3. Prieš įrašant asmenį į policijos rėmėjų sąrašą, tikrinama, ar pretendentas atitinka policijos rėmėjams keliamus reikalavimus. Atitinkančiam policijos rėmėjams keliamus reikalavimus asmeniui organizuojamas mokymas, jį baigęs, šis asmuo laiko egzaminą.
4. Policijos rėmėju negali būti:
>>> 1) už tyčinį nusikaltimą nuteistas asmuo, kol nepraėjo 5 metai nuo teistumo išnykimo ar panaikinimo, už neatsargų nusikaltimą nuteistas asmuo, kol teistumas neišnyko arba nebuvo panaikintas, už baudžiamąjį nusižengimą nuteistas asmuo, jeigu nuo apkaltinamojo nuosprendžio įsiteisėjimo dienos nepraėjo 3 metai, taip pat asmuo, kuriam Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymo nustatyta tvarka taikomi teismo įpareigojimai;
2) asmuo, kuris anksčiau dirbo statutiniu valstybės tarnautoju, teisėju, notaru, prokuroru, advokatu, antstoliu ar krašto apsaugos sistemoje ir buvo atleistas atitinkamai už pareigūno vardo pažeminimą, teisėjo vardą žeminantį poelgį, notarų profesinės etikos ir tarnybinius nusižengimus, prokuroro vardo pažeminimą, advokato profesinės etikos bei profesinės veiklos pažeidimus, antstolio profesinės ar tarnybinės veiklos pažeidimus ar kario vardą arba krašto apsaugos sistemos institucijas žeminančius teisės pažeidimus ir nuo šio atleidimo dienos nepraėjo 5 metai;
3) asmuo, kuris yra įstatymų nustatyta tvarka uždraustos organizacijos narys.
5. Patenkinus šio straipsnio 2 dalyje nurodytą prašymą, norintis tapti policijos rėmėju asmuo policijos įstaigos vadovo įsakymu įrašomas į policijos rėmėjų sąrašą ir pasirašo 3 metų savanoriškos veiklos sutartį, kurioje raštu pasižada neatlygintinai padėti policijai šiame įstatyme ir Policijos rėmėjų nuostatuose nustatytomis sąlygomis ir pagrindais. Praėjus 3 metų laikotarpiui, jeigu policijos rėmėjas aktyviai ir be pažeidimų vykdė jam keliamas užduotis ir baigė kvalifikacijos tobulinimo kursus, sutarties galiojimas pratęsiamas tam pačiam laikotarpiui. Apie nepatenkintą prašymą tapti policijos rėmėju pranešama prašymo pateikėjui ir jį rekomendavusiai organizacijai.
6. Jaunųjų policijos rėmėjų priėmimo ir atleidimo tvarka reglamentuojama policijos generalinio komisaro įsakymu.

### 1f0f883a5f92
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-07-01: Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymas
Register: the cited law is not in force since 2020-07-01.

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
29 straipsnis. Kreipimųsi nagrinėjimo Konstituciniame Teisme terminai ir eiliškumas
¶1 Konstitucinis Teismas, gavęs šio įstatymo nustatyta tvarka jam žinybingą kreipimąsi –prašymą ar paklausimą, turi ne vėliau kaip per 7 dienas pradėti tyrimą, t. y. pavesti konkrečiam Konstitucinio Teismo teisėjui pradėti išankstinį tyrimą.
¶2 Bylos nagrinėjimas turi būti užbaigtas ir Konstitucinio Teismo nutarimas ar išvada priimti ne vėliau kaip per 4 mėnesius nuo prašymo ar paklausimo gavimo Konstituciniame Teisme dienos, jeigu Konstitucinis Teismas nenustato kitaip. Konstitucinis Teismas negali pratęsti šioje dalyje nustatyto 4 mėnesių termino, kai nagrinėja bylą dėl įstatymo ar kito teisės akto, reglamentuojančio žemės paėmimą visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus, atitikties Konstitucijai.
¶3 Bylos paprastai nagrinėjamos eilės tvarka – pagal prašymų ar paklausimų gavimo Konstituciniame Teisme laiką. Prireikus Konstitucinis Teismas, atsižvelgdamas į bylos pobūdį ir kitas aplinkybes, gali paankstinti bylos nagrinėjimą arba nukelti jį vėlesniam laikui.
¶4 Bylų pagal Respublikos Prezidento dekretus, kuriuose prašoma ištirti, ar Vyriausybės aktas atitinka Konstituciją ir įstatymus, arba pagal Seimo nutarimo, kuriame prašoma ištirti, ar Lietuvos Respublikos įstatymas, kitas Seimo priimtas aktas atitinka Konstituciją, ar Respublikos Prezidento aktas, Vyriausybės aktas atitinka Konstituciją ir įstatymus, nagrinėjimas paankstinamas.
¶5 Bylos pagal Seimo paklausimus, ar Respublikos Prezidento sveikatos būklė leidžia jam eiti pareigas, ar Seimo narių ir valstybės pareigūnų, kuriems pradėta apkaltos byla, konkretūs veiksmai prieštarauja Konstitucijai, nagrinėjamos skubos tvarka.
>>> ¶6 Bylos pagal paklausimus, ar nebuvo pažeistas Lietuvos Respublikos rinkimų kodeksas rengiant ir vykdant rinkimus konkrečioje rinkimų apygardoje per Respublikos Prezidento ar Seimo narių rinkimus, išnagrinėjamos per šio įstatymo [[77 straipsnio trečiojoje dalyje]] nustatytą laiką.

Cited law (Lietuvos Respublikos Konstitucinio Teismo įstatymas), 77 straipsnis today:
77 straipsnis. Paklausimas dėl Rinkimų kodekso pažeidimo
¶1 Su paklausimu, ar nebuvo pažeistas Rinkimų kodeksas rengiant ir vykdant rinkimus konkrečioje rinkimų apygardoje per Respublikos Prezidento ar Seimo narių rinkimus, šio įstatymo 74 straipsnyje nurodytos institucijos kreipiasi į Konstitucinį Teismą ne vėliau kaip per 3 dienas po to, kai oficialiai paskelbiamas Vyriausiosios rinkimų komisijos sprendimas dėl rinkimų galutinių rezultatų toje rinkimų apygardoje nustatymo arba dėl laisvos Seimo nario vietos atsiradimo ar užėmimo.
¶2 Konstitucinis Teismas tiria ir vertina tik Vyriausiosios rinkimų komisijos sprendimus arba jos atsisakymą nagrinėti skundus dėl Rinkimų kodekso pažeidimų tais atvejais, kai sprendimai buvo priimti ar kita šios komisijos veika buvo padaryta pasibaigus balsavimui renkant Seimo narius ar Respublikos Prezidentą.
¶3 Paklausimas turi būti išnagrinėtas ne vėliau kaip per 120 valandų nuo jo įteikimo Konstituciniam Teismui. Į šiame straipsnyje nurodytus terminus įskaitomos ir ne darbo dienos.part_0be725b9a28b415790f62ad1341aaf9f Straipsnio pakeitimai:

### 716f106d2a02
Tool says: the cited place does not exist in the same law.
Details: „77 straipsnio trečiojoje dalyje“ → Lietuvos Respublikos Konstitucinio Teismo įstatymas 77 str. 3 d.
Reference: „77 straipsnio trečiojoje dalyje“ at 29 str. 6 d.

---

## Lietuvos Respublikos ne pelno organizacijų (įmonių) reorganizavimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Ne pelno organizacijos (įmonės), įsteigtos pagal Lietuvos Respublikos Vyriausybės 1992 m. gegužės 26 d. nutarimą Nr. 393 „Dėl ne pelno organizacijų (įmonių) įstatų pagrindinių nuostatų patvirtinimo“ (Žin., 1992, Nr. 21-628; 1995, Nr. 42-1035, Nr. 58-1454) ir Vyriausybės 1993 m. gegužės 24 d. nutarimą Nr. 354 „Dėl ne pelno organizacijų (įmonių) registravimo“ (Žin., 1993, Nr. 17-446; 1994, Nr. 78-1473), taip pat ne pelno organizacijos (įmonės), nurodytos Vyriausybės nutarimo Nr. 393 2.10 punkte, turi būti reorganizuotos į ne pelno organizacijas ar įmones, kurias nustato Asociacijų įstatymas (Žin., 1996, Nr. 32-786), Labdaros ir paramos fondų įstatymas (Žin., 1996, Nr. 32-787), Viešųjų įstaigų įstatymas (1996 m. liepos 3 d. Nr. I-1428), Visuomeninių organizacijų įstatymas (Žin., 1995, Nr. 18-400) ir Įmonių įstatymo [[6 straipsnis]] (Žin., 1990, Nr. 14-395; 1991, Nr. 13-330; 1993, Nr. 20-492, Nr. 32-729; 1995, Nr. 60-1503).

### 6ca7ac99fb50
Tool says: a law that is no longer in force is cited.
Details: „6 straipsnis“ → Lietuvos Respublikos įmonių įstatymas įmonių įstatymo
Reference: „6 straipsnis“ at 1 str. 1 d.
Register: the cited law is not in force since 2004-01-01.

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
32 straipsnis. Žala aplinkai, aplinkos būklės atkūrimas ir žalos aplinkai atlyginimas
¶1 Pripažįstama, kad žala aplinkai padaryta, jeigu yra tiesioginis ar netiesioginis neigiamas poveikis:
1) palaikomai ar siekiamai išlaikyti rūšių ar buveinių palankiai apsaugos būklei, taip pat biologinės įvairovės, miškų, kraštovaizdžio, saugomų teritorijų būklei;
2) paviršinio ir požeminio vandens ekologinei, cheminei, mikrobinei ir (arba) kiekybinei būklei ir (arba) ekologiniam pajėgumui (potencialui), kaip tai apibūdinta Lietuvos Respublikos vandens įstatyme, taip pat jūros aplinkos būklei, kaip tai apibūdinta Lietuvos Respublikos jūros aplinkos apsaugos įstatyme;
3) žemei, tai yra žemės užteršimas, kai teršalai pasklinda žemės paviršiuje, įterpiami į žemę ar po ja (į žemės gelmes);
4) kitiems aplinkos elementams ar kitoms jų funkcijoms.
¶2 Gamtos išteklių naudotojai ir asmenys, vykdantys ūkinę veiklą, (toliau – ūkio subjektai) privalo imtis visų būtinų priemonių, kad būtų išvengta žalos aplinkai, žmonių sveikatai ir gyvybei, kitų asmenų turtui ir interesams, o padariusieji žalos aplinkai privalo kuo skubiau imtis veiksmų, užtikrinančių teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo. Padariusieji žalos aplinkai asmenys taip pat privalo aplinkos ministro nustatytais atvejais atkurti aplinkos būklę, taikydami aplinkos atkūrimo priemones aplinkos ministro nustatyta tvarka. Tais atvejais, kai žala aplinkai šio įstatymo nustatyta tvarka pripažįstama žala, darančia reikšmingą neigiamą poveikį aplinkai (išskyrus reikšmingą neigiamą poveikį žemei), šią žalą aplinkai padarę asmenys privalo atkurti aplinkos būklę iki pirminės būklės, taikydami aplinkos atkūrimo priemones aplinkos ministro nustatyta tvarka. Tais atvejais, kai žala aplinkai šio įstatymo nustatyta tvarka pripažįstama žala, darančia reikšmingą neigiamą poveikį žemei, šią žalą žemei padarę asmenys privalo atkurti aplinkos būklę iki būklės, kai pašalinama didelė grėsmė, kad žemės užteršimas neigiamai paveiks žmonių sveikatą, taikydami aplinkos atkūrimo priemones aplinkos ministro nustatyta tvarka. Pirminė būklė nustatoma pagal turimą informaciją apie geriausią aplinkos būklę, kuri buvo žalos aplinkai padarymo metu ir kuri būtų buvusi, jeigu žala aplinkai nebūtų padaryta.
¶3 Padariusieji žalos aplinkai asmenys privalo šio įstatymo nustatyta tvarka atlyginti žalą aplinkai ir kitus susijusius nuostolius, nurodytus šio įstatymo 33 straipsnio antrojoje dalyje. Žalos aplinkai ir kitų susijusių nuostolių dydis sumažinamas asmenų savo lėšomis įgyvendintų priemonių, kuriomis buvo atkurta aplinka ar sumažinta padaryta žala, išlaidų dydžiu.
¶4 Žala aplinkai vertinama ir žalos aplinkai atlyginimo dydis apskaičiuojamas pagal aplinkos ministro patvirtintą metodiką, įvertinant pirminę aplinkos būklę (sąlygas), neigiamo poveikio aplinkai reikšmingumą, natūralaus aplinkos atsikūrimo galimybes ir laiką, atliktus veiksmus, užtikrinančius teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo, taip pat pritaikytas aplinkos atkūrimo priemones.
>>> ¶5 Žala natūralioms buveinėms ir saugomoms rūšims nelaikomas Lietuvos Respublikos saugomų teritorijų įstatymo [[24^1 straipsnio 10 ir 11 dalyse]], Lietuvos Respublikos saugomų gyvūnų, augalų ir grybų rūšių įstatymo 14, 16 straipsnių ir 17 straipsnio 2 dalyje nustatyta tvarka iki ūkinės veiklos vykdymo pradžios nustatytas ir įvertintas neigiamas aplinkos ar jos elementų pokytis, atsiradęs dėl neigiamo ūkinės veiklos poveikio, kuriam esant atsakinga institucija leido vykdyti šią ūkinę veiklą.
¶6 Tais atvejais, kai žala aplinkai pripažįstama žala, darančia reikšmingą neigiamą poveikį aplinkai, šią žalą aplinkai padaręs asmuo privalo savo išlaidomis imtis veiksmų, užtikrinančių teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo, ir (arba) aplinkos atkūrimo priemonių aplinkos ministro nustatyta tvarka nepaisant to, kad žalą aplinkai lėmė teršimas, kuris buvo leidžiamas ir atitiko leidimo sąlygas ir teisės aktuose nustatytus aplinkos apsaugos reikalavimus, taikytus teršimo metu. Tais atvejais, kai žala aplinkai nepripažįstama žala, darančia reikšmingą neigiamą poveikį aplinkai, žalos aplinkai atlyginimo dydis neskaičiuojamas ir nereikalaujama jos atlyginti, taip pat nereikalaujama imtis veiksmų, užtikrinančių teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo, ir (arba) aplinkos atkūrimo priemonių, jei žalą aplinkai lėmė teršimas, kuris buvo aiškiai leidžiamas ir visiškai atitiko leidimo sąlygas ir teisės aktuose nustatytus aplinkos apsaugos reikalavimus, taikytus teršimo metu.

Cited law (Lietuvos Respublikos saugomų teritorijų įstatymas): there is no heading „24^1 straipsnis“ in the law today.
Straipsnio „24^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 23, 24, 25 (iš viso antraščių: 35).

### c6446e9d8b71
Tool says: the cited place does not exist in the other law.
Details: „24^1 straipsnio 10 ir 11 dalyse“ → Lietuvos Respublikos saugomų teritorijų įstatymas 24^1
Reference: „24^1 straipsnio 10 ir 11 dalyse“ at 32 str. 5 d.

---

## Lietuvos Respublikos atsiskaitymų baigtinumo mokėjimo ir vertybinių popierių atsiskaitymo sistemose įstatymas
Citing article, whole:
7 straipsnis. Įskaitymas
1. Pervedimo nurodymai, mokėjimo nurodymai ir jų įskaitymas yra galiojantys ir net sustabdžius operacijas arba pradėjus sistemos dalyvio bankroto procesą negali būti ginčijami trečiųjų asmenų, jeigu pervedimo nurodymai ir (ar) mokėjimo nurodymai buvo įtraukti į sistemą iki sistemos dalyvio operacijų sustabdymo ir (ar) jo bankroto proceso pradžios. Ši nuostata taikoma ir tuo atveju, kai sąveikaujančios sistemos dalyvio arba sąveikaujančios sistemos operatoriaus, kuris nėra sistemos dalyvis, operacijos yra sustabdytos arba pradėtas bankroto procesas. Jeigu sąveikaujančių sistemų taisyklėse aiškiai nenustatytos kitos nuostatos, sistemos taisyklių nuostatoms, reglamentuojančioms pervedimo nurodymų ir mokėjimo nurodymų įtraukimo į sistemą momentą, neturi įtakos jokios kitų sąveikaujančių sistemų taisyklės.
>>> 2. Operacijų sustabdymo ir (ar) bankroto proceso pradžios darbo dieną su sistema arba sąveikaujančia sistema susijusiems įsipareigojimams, atsiradusiems iki sistemos dalyvio arba sąveikaujančios sistemos operatoriaus, kuris nėra sistemos dalyvis, operacijų sustabdymo ir (ar) bankroto proceso pradžios, įvykdyti panaudojamos to dalyvio atsiskaitymų sąskaitoje esančios lėšos ir (ar) vertybiniai popieriai. Lietuvos Respublikos civilinio kodekso [[6.923 straipsnio 2 dalyje]] nurodytas eiliškumas, kai sąskaitoje nepakanka lėšų visiems pareikštiems reikalavimams patenkinti, taikomas tik po to, kai įvykdomi dalyvio su sistema arba sąveikaujančia sistema susiję įsipareigojimai.
3. Sistemos operatorius, atsiskaitymų tarpininkas, pagrindinė sandorio šalis arba tarpuskaitos namai, sužinoję apie tai, kad sustabdomos sistemos dalyvio operacijos ir (ar) pradedamas jo bankroto procesas, turi imtis visų įmanomų priemonių, kad to dalyvio pateikiami sistemai pervedimo nurodymai ir (ar) mokėjimo nurodymai nebūtų įtraukiami į sistemą.
4. Jeigu pervedimo nurodymai ir (ar) mokėjimo nurodymai buvo įtraukti į sistemą sustabdžius operacijas ir (ar) pradėjus bankroto procesą ir šie nurodymai įvykdomi operacijų sustabdymo ir (ar) bankroto proceso pradžios darbo dieną, jie yra galiojantys ir negali būti ginčijami trečiųjų asmenų tik tuo atveju, jeigu sistemos operatorius gali įrodyti, kad iki to laiko, kai tokių pervedimo nurodymų ir (ar) mokėjimo nurodymų jau nebuvo galima atšaukti, jis nežinojo ir neturėjo žinoti apie operacijų sustabdymo ir (ar) bankroto proceso pradžią.
5. Sandorio, sudaryto iki operacijų sustabdymo ir (ar) bankroto proceso pradžios, pripažinimas negaliojančiu pagal Lietuvos Respublikos arba sistemos dalyvio, sąveikaujančios sistemos dalyvio ar sąveikaujančios sistemos operatoriaus, kuris nėra sistemos dalyvis, bankrotą reglamentuojančius įstatymus ar kitais pagrindais nepanaikina pervedimo nurodymų, mokėjimo nurodymų bei jų įskaitymo ir gali turėti įtakos tik mokėtojo ir gavėjo tarpusavio teisėms ir įsipareigojimams, bet ne sistemai.
6. Sistemos dalyvis ar tretieji asmenys negali atšaukti pervedimo nurodymo ir (ar) mokėjimo nurodymo nuo sistemos taisyklėse nustatyto momento. Jeigu sąveikaujančių sistemų taisyklėse aiškiai nenustatytos kitos nuostatos, sistemos taisyklių nuostatoms, reglamentuojančioms pervedimo nurodymų ar mokėjimo nurodymų neatšaukiamumo momentą, neturi įtakos jokios kitų sąveikaujančių sistemų taisyklės.

Cited law (Civilinis kodeksas), 6.923 straipsnis today:
6.923 straipsnis. Lėšų nurašymo eiliškumas
¶1 Lėšos nurašomos pagal kliento nurodymų ir kitų dokumentų gavimo eilę (kalendorinis eiliškumas), jeigu įstatymai nenustato ko kita.

### 6aba93e86c7e
Tool says: the cited place does not exist in the other law.
Details: „6.923 straipsnio 2 dalyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa 6.923 str. 2 d.
Reference: „6.923 straipsnio 2 dalyje“ at 7 str. 2 d.

---

## Lietuvos Respublikos naftos produktų ir naftos valstybės atsargų įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Ataskaitiniai metai – kalendoriniai metai, kurių naftos produktų ir naftos vidaus suvartojimo arba grynojo importo duomenys naudojami apskaičiuojant kauptinų arba faktiškai kaupiamų naftos produktų ir naftos atsargų kiekį.
>>> 2. Įpareigotosios įmonės – naftos perdirbimo įmonės, naftos produktus ir (ar) naftą importuojančios įmonės ir juos įvežančios įmonės, išskyrus viešąją įstaigą Lietuvos energetikos agentūrą (toliau – Agentūra), kurios pagal šio įstatymo nuostatas kaupia ir tvarko naftos produktų ir naftos atsargas ir kurių perdirbtų ar pagamintų, importuotų ar įvežtų naftos produktų ir naftos kiekis per metus viršija 100 tonų. Nurodytas kiekis skaičiuojamas sumuojant įpareigotųjų įmonių ir su jomis susijusių asmenų, kaip tai apibrėžta Lietuvos Respublikos pridėtinės vertės mokesčio įstatyme, įmonių perdirbtų ar pagamintų, importuotų ar įvežtų naftos produktų ir naftos kiekį per metus.
3. Komercinės naftos produktų ir naftos atsargos (toliau – komercinės atsargos) – įpareigotųjų įmonių kaupiamos ir tvarkomos naftos produktų ir naftos atsargos, kurių pagal šį įstatymą kaupti neprivaloma.
4. Naftos perdirbimo įmonė – Lietuvos Respublikoje registruota įmonė ar užsienio įmonės filialas, kurie perdirbdami nuosavybės teise sau priklausančias žaliavas ar kitokiu būdu gamina naftos produktus, skirtus vartoti šalies viduje. Prie šių įmonių taip pat priskiriamos įmonės, kurios naudojasi naftos produktų gamybos paslauga ir parduoda naftos produktus, skirtus vartoti šalies viduje.
5. Naftos produktus ir (ar) naftą importuojanti įmonė – Lietuvos Respublikoje registruota įmonė ar užsienio įmonės filialas, kurie iš Europos Sąjungos muitų teritorijai nepriskirtų šalių arba teritorijų importuoja naftos produktus ir (ar) naftą, skirtus vartoti šalies viduje.
6. Naftos produktus ir (ar) naftą įvežanti įmonė – Lietuvos Respublikoje registruota įmonė ar užsienio įmonės filialas, kurie įveža iš kitos valstybės narės naftos produktus ir (ar) naftą, skirtus vartoti šalies viduje.
7. Naftos produktų ir naftos atsargos (toliau – atsargos) – energetikos produktų, nurodytų 2008 m. spalio 22 d. Europos Parlamento ir Tarybos reglamente (EB) Nr. 1099/2008 dėl energetikos statistikos, atsargos, įskaitant specialiąsias naftos produktų atsargas.
TAR pastaba. 7 dalis taikoma nuo 1974 m. lapkričio 18 d. Susitarimo dėl tarptautinės energetikos programos įsigaliojimo Lietuvos Respublikai dienos.
8. Naftos produktų ir naftos atsargų kaupimas (toliau – atsargų kaupimas) – naftos produktų ir naftos atsargų ir (ar) reikalavimo teisių į naftos produktus ir naftos atsargas įgijimas, vykdant šiame įstatyme nustatytus įpareigojimus.
9. Naftos produktų ir naftos atsargų naudojimas (toliau – atsargų naudojimas) – naftos produktų ir naftos atsargų ėmimas energijai gaminti ar kitiems tikslams, jų pardavimas laikantis šio ir kitų įstatymų nustatytos tvarkos ir apribojimų.
10. Naftos produktų ir naftos atsargų sudarymo reglamentavimas (toliau – atsargų sudarymo reglamentavimas) – naftos produktų ir naftos atsargų nomenklatūros, lėšų dydžio, atsargų kiekio, jų sukaupimo terminų, laikymo sąlygų nustatymas.
11. Naftos produktų ir naftos atsargų tvarkymas (toliau – atsargų tvarkymas) – naftos produktų ir naftos atsargų laikymas, apskaita, keitimas, nurašymas ir kiti būtini susiję veiksmai šio ir kitų įstatymų nuostatoms įgyvendinti.
12. Naftos produktų ir naftos grynasis importas (toliau – grynasis importas) – bendras energijos gamybai ir kitiems tikslams į šalį importuojamų naftos produktų ir naftos kiekis.
13. Naftos produktų ir naftos vidaus suvartojimas (toliau – vidaus suvartojimas) – bendras energijos gamybai ir kitokiems tikslams šalyje pristatytas naftos produktų ir naftos kiekis. Šis kiekis apima naftos produktų ir naftos kiekį, pristatytą energijos gamybos sektoriui ir galutiniam vartojimui pramonės, transporto ir kituose sektoriuose bei namų ūkiuose, taip pat energetikos įmonių, išskyrus naftos perdirbimo įmonių, vidaus reikmėms suvartojamus naftos produktų ir naftos kiekius.
14. Specialiosios naftos produktų atsargos (toliau – specialiosios atsargos) – valstybės lėšomis Agentūros kaupiamos naftos produktų atsargos.
15. Valstybės narės subjektas – valstybės narės pilietis ar kitas fizinis asmuo, kuris naudojasi Europos Sąjungos teisės aktuose jam suteiktomis judėjimo valstybėse narėse teisėmis, arba valstybėje narėje įsteigtas juridinis asmuo ar kita organizacija, jų padaliniai.
16. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos energetikos įstatyme ir Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatyme.
ANTRASIS SKIRSNIS
ATSARGŲ KAUPIMO ĮGYVENDINIMO IR PRIEŽIŪROS SUBJEKTAI

### 5e82973af3ad
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „ir su jomis susijusių asmenų“ apibrėžiama pagal  pridėtinės vertės mokesčio įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## LIETUVOS RESPUBLIKOS SOCIALINIŲ IŠMOKŲ PERSKAIČIAVIMO IR MOKĖJIMO LAIKINASIS ĮSTATYMAS 2009 m. gruodžio 9 d. Nr. XI-537 Vilnius
Citing article, whole:
7 straipsnis. Kompensacinis priedas
1. Asmenims, kurių valstybinės socialinio draudimo pensijos dydis iki šios pensijos perskaičiavimo viršijo ribinį valstybinės socialinio draudimo pensijos dydį, tačiau po perskaičiavimo valstybinės socialinio draudimo pensijos dydis yra mažesnis negu ribinis valstybinės socialinio draudimo pensijos dydis, mokamas kompensacinis priedas, lygus ribinio valstybinės socialinio draudimo pensijos dydžio ir perskaičiuotos valstybinės socialinio draudimo pensijos dydžio skirtumui.
2. Kompensacinis priedas asmeniui, kuriam paskirta valstybinė socialinio draudimo netekto darbingumo, netekus 45–55 procentų darbingumo, pensija (III grupės invalidumo pensija), apskaičiuojamas pagal valstybinės socialinio draudimo netekto darbingumo pensijos dydį, netekus 60–70 procentų darbingumo (II grupės invalidumo pensija), o po to mažinamas 50 procentų.
3. Valstybinių socialinio draudimo našlaičių (maitintojo netekimo) pensijų gavėjams kompensacinis priedas apskaičiuojamas šio straipsnio 1 dalyje nustatyta tvarka, taikant pusės ribinio valstybinės socialinio draudimo pensijos dydžio dydį.
4. Asmenims, kurie gauna užsienio valstybės pensiją, asmens teisė gauti kompensacinį priedą nustatoma asmeniui pateikus duomenis apie užsienio valstybės paskirtos pensijos dydį, jeigu Valstybinio socialinio draudimo fondo administravimo įstaigos neturi šių duomenų. Duomenis apie užsienio valstybės paskirtos pensijos dydį asmuo privalo teikti Valstybinio socialinio draudimo fondo administravimo įstaigai kas ketvirtį. Asmens teisė gauti kompensacinį priedą nustatoma sumuojant šio įstatymo 6 straipsnyje nustatyta tvarka asmens perskaičiuotos valstybinės socialinio draudimo pensijos dydį ir užsienio valstybės paskirtos pensijos dydį (toliau šiame straipsnyje – pensijų suma). Jeigu asmens iki perskaičiavimo gautų pensijų sumos dydis viršijo ribinį valstybinės socialinio draudimo pensijos dydį, tačiau po perskaičiavimo pensijų sumos dydis yra mažesnis negu ribinis valstybinės socialinio draudimo pensijos dydis, kompensacinio priedo dydis yra lygus ribinio valstybinės socialinio draudimo pensijos dydžio ir pensijų sumos po perskaičiavimo dydžio skirtumui. Kompensacinis priedas šiems asmenims mokamas taikant Valstybinių socialinio draudimo pensijų įstatymo 41 straipsnio 1 dalies nuostatas.
5. Atsiradus aplinkybėms, dėl kurių valstybinės socialinio draudimo pensijos dydis perskaičiuojamas (asmeniui pateikus papildomus dokumentus apie stažą, draudžiamąsias pajamas, turėtas iki pensijos paskyrimo, ir kitus), asmens teisė gauti kompensacinį priedą nustatoma iš naujo.
6. Tais atvejais, kai šio straipsnio nustatyta tvarka apskaičiuotas kompensacinis priedas yra mažesnis negu vienas litas, šis priedas nemokamas.

### xd6c47edc769
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 1971-07-05, key: ['EU', 'reglament', '1408/71'], issuer: draudimo pensijos paskirtos vadovaujantis, dates: {'1971-06-14': 2, '1971-07-05': 1}

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
53 straipsnis. Seimo komitetų posėdžiai
1. Seimo sesijos metu eiliniai komitetų posėdžiai paprastai rengiami ne rečiau kaip kartą per savaitę. Seimo posėdžio metu komitetų posėdžiai rengiami tik Seimui sutikus. Tarp eilinių Seimo sesijų komitetų posėdžiai rengiami pagal poreikį.
2. Eiliniai ir neeiliniai komitetų posėdžiai rengiami komitetų pirmininkų sprendimu. Neeiliniai komitetų posėdžiai rengiami ir ne mažiau kaip 1/3 komiteto narių reikalavimu, taip pat Seimo ar Seimo valdybos pavedimu. Preliminari eilinio komiteto posėdžio darbotvarkė paprastai yra tvirtinama ankstesnio komiteto posėdžio metu. Neeilinio komiteto posėdžio metu yra svarstomi tik komiteto posėdžio iniciatorių pateikti klausimai.
3. Komitetai gali rengti uždarus posėdžius, kai svarstymo metu pateikiama informacija, susijusi su valstybės ar komercine paslaptimi, bei kita informacija, kurios naudojimą bei platinimą riboja įstatymai. Sprendimas rengti uždarą posėdį priimamas komiteto narių balsų dauguma.
4. Komitetų posėdžiai ir priimami sprendimai yra teisėti, kai posėdyje dalyvauja daugiau kaip pusė visų komiteto narių. Komiteto posėdžiams pirmininkauja komiteto pirmininkas arba jo pavedimu pirmininko pavaduotojas. Kai komiteto pirmininkas ir jo pavaduotojas šiame statute nustatytais atvejais ar dėl kitų objektyvių aplinkybių negali toliau atlikti komiteto pirmininko ir komiteto pirmininko pavaduotojo funkcijų, o nauji komiteto pirmininkas ir jo pavaduotojas Seimo dar nepatvirtinti, komiteto pirmininko funkcijas atlieka vyriausias pagal amžių komiteto narys.
5. Komitetų posėdžiuose, taip pat ir uždaruose, patariamojo balso teise gali dalyvauti į tuos komitetus neįeinantys kiti Seimo nariai.
6. Komitetai gali kviesti į posėdžius kitus Seimo narius, taip pat savivaldybių tarybų narius, ministerijų, kitų valstybės institucijų, partijų, visuomeninių organizacijų, mokslo įstaigų atstovus, specialistus, mokslininkus ir kitus reikalingus asmenis, suderinę tai su tų institucijų ar organizacijų vadovais.
7. Komitetų posėdžiai yra atviri visuomenės informavimo priemonių atstovams, išskyrus uždarus posėdžius.
8. Komiteto pirmininkas, prireikus savo iniciatyva arba gavęs komiteto nario prašymą dalyvauti komiteto posėdyje nuotoliniu būdu, priima sprendimą komiteto posėdį organizuoti nuotoliniu būdu. Apie priimtą sprendimą komiteto posėdį organizuoti nuotoliniu būdu nedelsiant elektroninių ryšių priemonėmis turi būti pranešta komiteto nariams ir kitiems posėdžio dalyviams. Šiame nuotoliniu būdu organizuojamame posėdyje kiti komiteto nariai ir kiti posėdžio dalyviai savo pasirinkimu gali dalyvauti nuotoliniu būdu arba atvykę į komiteto posėdžių salę. Komiteto posėdis nuotoliniu būdu organizuojamas mutatis mutandis laikantis šio statuto 186^13 straipsnio 3 dalyje ir 186^14 straipsnyje nustatytų reikalavimų. Šiuo atveju taikomos šio statuto 186^15 straipsnio nuostatos dėl ginčų nagrinėjimo ypatumų.
>>> 9. Šio straipsnio [[8 dalyje]] nurodytas prašymas komiteto pirmininkui gali būti pateiktas ne vėliau kaip prieš 24 valandas iki komiteto posėdžio pradžios. Apie prašymo pateikimą komiteto narys taip pat turi pranešti komiteto biurui.
10. Šio straipsnio 8 dalies nuostatos netaikomos ir komiteto posėdis negali vykti nuotoliniu būdu, kai rengiamas uždaras posėdis ir jame pateikiama Lietuvos Respublikos valstybės ir tarnybos paslapčių įstatyme nustatyta įslaptinta informacija.
11. Neatidėliotinais atvejais komiteto posėdis dėl Seimo nario užsienio komandiruotės ar kelionės gali būti organizuojamas ir apklausos būdu.
12. Komitetų posėdžiai, išskyrus uždarus posėdžius ir šio straipsnio 11 dalyje nurodytus posėdžius, yra transliuojami Seimo interneto svetainėje, o šių komitetų posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka.

Cited place: in the same article, shown above.

OLDER EDITION (2021-10-15) of the cited article:
53 straipsnis. Seimo komitetų posėdžiai
1. Sesijos metu eiliniai komitetų posėdžiai rengiami ne rečiau kaip kartą per savaitę. Seimo posėdžio metu komitetų posėdžiai rengiami tik Seimui sutikus. Tarp eilinių Seimo sesijų paprastai daroma komitetų darbo 1 mėnesio pertrauka.
2. Eiliniai ir neeiliniai komitetų posėdžiai rengiami komitetų pirmininkų siūlymu. Neeiliniai komitetų posėdžiai rengiami ir ne mažiau kaip 1/3 komiteto narių reikalavimu, taip pat Seimo ar Seimo valdybos pavedimu. Preliminari eilinių komiteto posėdžių darbotvarkė paprastai yra tvirtinama ankstesnio komiteto posėdžio metu. Neeilinio posėdžio metu yra svarstomi tik komiteto posėdžio iniciatorių pateikti klausimai.
3. Komitetai gali rengti uždarus posėdžius, kai svarstymo metu pateikiama informacija, susijusi su valstybės ar komercine paslaptimi, bei kita informacija, kurios naudojimą bei platinimą riboja įstatymai. Sprendimas rengti uždarą posėdį priimamas komiteto narių balsų dauguma.
4. Komitetų posėdžiai ir priimami sprendimai yra teisėti, kai posėdyje dalyvauja daugiau kaip pusė visų komiteto narių. Komiteto posėdžiams pirmininkauja komiteto pirmininkas arba jo pavedimu pirmininko pavaduotojas. Kol komiteto pirmininkas Seimo nepatvirtintas, komiteto posėdžiams pirmininkauja vyriausias pagal amžių komiteto narys.
5. Komitetų posėdžiuose, taip pat ir uždaruose, patariamojo balso teise gali dalyvauti į tuos komitetus neįeinantys kiti Seimo nariai.
6. Komitetai gali kviesti į posėdžius kitus Seimo narius, taip pat savivaldybių tarybų narius, ministerijų, kitų valstybės institucijų, partijų, visuomeninių organizacijų, mokslo įstaigų atstovus, specialistus, mokslininkus ir kitus reikalingus asmenis, suderinę tai su tų institucijų ar organizacijų vadovais.
7. Komitetų posėdžiai yra atviri visuomenės informavimo priemonių atstovams, išskyrus uždarus posėdžius.
8. Neatidėliotinais atvejais komiteto posėdis dėl Seimo nario užsienio komandiruotės ar kelionės gali būti organizuojamas ir apklausos būdu.
9. Komitetų posėdžiai, išskyrus uždarus posėdžius ir šio straipsnio 8 dalyje nurodytus posėdžius, yra transliuojami Seimo interneto svetainėje, o šių komitetų posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka.

OLDER EDITION (2021-10-15) of the citing provision (53 str. 9 d.):
9. Komitetų posėdžiai, išskyrus uždarus posėdžius ir šio straipsnio 8 dalyje nurodytus posėdžius, yra transliuojami Seimo interneto svetainėje, o šių komitetų posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka.

### acf84e7870e1
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „8 dalyje“ veda į  Seimo statutas 53 str. 8 d., bet tekstas, kuris ten buvo 2021-10-15 redakcijoje, dabar yra 53 str. 11 d.
Reference: „8 dalyje“ at 53 str. 9 d.

---

## Lietuvos Respublikos akcizų įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Akcizais apmokestinamų prekių importas – akcizais apmokestinamų prekių išleidimas į laisvą apyvartą pagal Sąjungos muitinės kodekso 201 straipsnį.
2. Akcizais apmokestinamų prekių sandėlio savininkas – asmuo, šio įstatymo ir kitų teisės aktų nustatyta tvarka įsteigęs akcizais apmokestinamų prekių sandėlį. Akcizais a […]
3. Akcizais apmokestinamų prekių sandėlio savininko, registruoto gavėjo, registruoto siuntėjo ar patvirtinto gavėjo prievolių įvykdymo užtikrinimo dokumentas – centriniam […]
4. Akcizais apmokestinamų prekių sandėlis – patalpa ir (arba) teritorija, kuriose šio įstatymo ir kitų teisės aktų nustatyta tvarka leidžiama laikyti (įskaitant saugojimą […]
>>> 5. Akcizais apmokestinamų prekių vežimo dokumentas – dokumentas, naudojamas, kai akcizais apmokestinamos prekės (jeigu tai energiniai produktai – tik šio įstatymo 2 priede nurodytos prekės) gabenamos taikant akcizų mokėjimo laikino atidėjimo režimą. Akcizais apmokestinamų prekių vežimo dokumentas parengiamas vadovaujantis 2009 m. liepos 24 d. Komisijos reglamento (EB) Nr. 684, kuriuo įgyvendinamos Tarybos direktyvos 2008/118/EB nuostatos, susijusios su akcizais apmokestinamų prekių, kurioms pritaikytas akcizų mokėjimo laikino atidėjimo režimas, gabenimo kompiuterinėmis procedūromis (toliau – Reglamentas (EB) Nr. 684/2009), nuostatomis. Centrinis mokesčių administratorius turi teisę nustatyti papildomus Lietuvos Respublikoje išrašomų akcizais apmokestinamų prekių vežimo dokumentų reikalavimus, kai šioje dalyje nurodytas reglamentas valstybei narei suteikia tokią teisę.
6. Akcizų mokėjimo laikino atidėjimo režimas – apmokestinimo režimas, kai akcizais apmokestinamos prekės gaminamos, perdirbamos, maišomos, laikomos (įskaitant saugojimą)  […]
7. Alkoholiniai gėrimai – alus, vynas iš šviežių vynuogių, kiti fermentuoti gėrimai ir tarpiniai produktai, kaip tai apibrėžta šiame straipsnyje.
8. Alus – Kombinuotosios nomenklatūros (toliau – KN) 2203 pozicijoje klasifikuojamas alkoholinis gėrimas, kurio faktinė tūrinė alkoholio koncentracija procentais yra dide […]
8^1. Anglies dioksido dedamoji (toliau – CO2 dedamoji) – eurais išreiškiama akcizų tarifo dalis, taikoma akcizais apmokestinamam energiniam produktui.
9. Apdorotas tabakas – cigaretės, cigarai ir cigarilės, rūkomasis tabakas, kaip tai apibrėžta šiame straipsnyje.
9^1. Atsisakymas išieškoti akcizus – atleidimas nuo pareigos sumokėti nesumokėtą akcizų sumą.
10. Cigarai ir cigarilės – šie produktai:
1) paruošti rūkyti tabako ritinėliai, įvynioti į išorinį apvalkalą, pagamintą iš natūralaus tabako;
2) paruošti rūkyti, užpildyti smulkinto tabako mišiniu tabako ritinėliai, kuriuos visiškai dengia įprastos cigaro spalvos išorinis apvalkalas, pagamintas iš regeneruoto t […]
11. Cigaretės – šie produktai:
1) paruošti rūkyti tabako ritinėliai, nepriskirtini prie cigarų ar cigarilių pagal šio straipsnio 10 dalies nuostatas;
2) tabako ritinėliai, kurie nepramoniniu būdu gali būti įkišti į vamzdelius, pagamintus iš cigarečių popieriaus;
3) tabako ritinėliai, kurie nepramoniniu būdu gali būti įvynioti į cigarečių popierių.
11^1. Cukrūs – kaip apibrėžta 2011 m. spalio 25 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1169/2011 dėl informacijos apie maistą teikimo vartotojams, kuriuo iš […]
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
11^2. Elektroninių cigarečių skystis – elektroninėms cigaretėms skirtas skystas gaminys, 2019 metų KN versijoje klasifikuojamas 3824 99 56 ir 3824 99 57 subpozicijose (įs […]
12. Elektros energija – KN 2716 pozicijoje klasifikuojama energija.
13. Energiniai produktai – šio įstatymo 1 priede nurodyti produktai.
14. Etilo alkoholis – visi šie produktai:
1) KN 2207 ir 2208 pozicijose klasifikuojami produktai, kurių faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, taip pat kai šie produktai  […]
2) KN 2204, 2205 ir 2206 pozicijose klasifikuojami produktai, kurių faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 22 procentai;
3) etilo alkoholio turintys produktai, nepaisant, ar tai tirpalas (skysto pavidalo), ar ne.
15. Sąjungos muitų teritorija – teritorija, apibrėžta Sąjungos muitinės kodekso 4 straipsnyje.
16. Europos Sąjungos teritorija – valstybių narių teritorijos, kaip jos apibrėžtos šio straipsnio 33 dalyje.
17. Faktinė tūrinė alkoholio koncentracija procentais – 20 °C temperatūros gryno alkoholio tūrio dalių skaičius, tenkantis tos pačios temperatūros produkto 100 tūrio dali […]
17^1. Gėrimų koncentratai – maisto produktai, kuriuos skiedžiant vandeniu arba kitais skysčiais ruošiami nealkoholiniai saldinti gėrimai.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
18. Importo vieta – vieta, kurioje prekės yra tuo metu, kai jos išleidžiamos į laisvą apyvartą pagal Sąjungos muitinės kodekso 201 straipsnį.
18^1. Kaitinamojo tabako produktai – prie cigarų ir cigarilių, cigarečių ir rūkomojo tabako, kaip jie apibrėžti šio straipsnio 10, 11 ir 27 dalyse, nepriskiriami tabako g […]
19. Kita valstybė narė – bet kuri valstybė narė, išskyrus Lietuvos Respubliką.
20. Kiti fermentuoti gėrimai – kiti ramūs ir putojantys fermentuoti gėrimai, kaip jie apibrėžti šio straipsnio 21 ir 22 dalyse.
21. Kiti putojantys fermentuoti gėrimai – alkoholiniai gėrimai, kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2206 00 31 ir 2206 00 39, taip pat KN 2204 10, 2204 21 06, 2204 21 07, 2204 21 08, 2204 21 09, 2204 29 10 subpozicijose ir KN 2205 pozicijoje (išskyr […]
2) pateikiami išpilstyti į butelius su grybo pavidalo kamščiais, kurie pritvirtinti raiščiais arba apkaustais, arba pateikiami kitaip, jeigu jų perteklinis slėgis dėl išt […]
3) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų, o jeigu ji yra didesnė kaip 8,5 procento, ji turi  […]
22. Kiti ramūs fermentuoti gėrimai – alkoholiniai gėrimai, kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2204 ir 2205 pozicijose (išskyrus gėrimus, kurie pagal šį įstatymą laikomi vynais iš šviežių vynuogių arba kitais putojančiais fermentuotais gėrimais […]
2) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų, o jeigu ji yra didesnė kaip 5,5 procento, ji turi  […]
22^1. Nealkoholiniai saldinti gėrimai (toliau – saldinti gėrimai) – pridėtinių cukrų, kai jų kiekis 100 ml gėrimo viršija 2,5 g, ar saldiklių turintis vanduo, mineralinis […]
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
22^2. Neapdorotas tabakas – prie apdoroto tabako, kaip jis apibrėžtas šio straipsnio 9 dalyje, ir kaitinamojo tabako produktų, kaip jie apibrėžti šio straipsnio 18^1 daly […]
22^3. Neteisėtas prekių įvežimas – prekių, kurioms nebuvo įforminta išleidimo į laisvą apyvartą procedūra pagal Sąjungos muitinės kodekso 201 straipsnį ir dėl kurių atsir […]
22^4. Paskirties valstybė narė – valstybė narė, į kurią turi būti pristatytos arba kurioje turi būti naudojamos akcizais apmokestinamos prekės pagal šio įstatymo ar tolyg […]
22^5. Patvirtintas akcizais apmokestinamų prekių gavėjas (toliau – patvirtintas gavėjas) – asmuo, kuris šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka yra […]
22^6. Patvirtintas akcizais apmokestinamų prekių siuntėjas (toliau – patvirtintas siuntėjas) – asmuo, kuris šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka […]
22^7. Pridėtiniai cukrūs – nealkoholinių saldintų gėrimų gamybos metu pridedami cukrūs.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
23. Putojantis vynas iš šviežių vynuogių – alkoholinis gėrimas, kuris atitinka visus šiuos požymius:
1) klasifikuojamas KN 2204 10, 2204 21 06, 2204 21 07, 2204 21 08, 2204 21 09 arba 2204 29 10 subpozicijoje, arba KN 2205 pozicijoje;
2) pateikiamas išpilstytas į butelius su grybo pavidalo kamščiais, kurie pritvirtinti raiščiais arba apkaustais, arba pateikiamas kitaip, jeigu jo perteklinis slėgis dėl  […]
3) jo faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų ir yra gauta tik fermentuojant.
24. Ramus vynas iš šviežių vynuogių – alkoholinis gėrimas, kuris atitinka abu šiuos požymius:
1) klasifikuojamas KN 2204 arba 2205 pozicijoje;
2) jo faktinė tūrinė alkoholio koncentracija procentais yra:
a) didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų ir yra gauta tik fermentuojant, arba
b) didesnė kaip 15 procentų, bet ne didesnė kaip 18 procentų ir yra gauta tik fermentuojant, o gėrimas pagamintas nepridedant cukraus.
25. Registruotas akcizais apmokestinamų prekių gavėjas (toliau – registruotas gavėjas) – asmuo, kuris šio įstatymo ir kitų teisės aktų nustatyta tvarka yra įsiregistravęs […]
26. Registruotas akcizais apmokestinamų prekių siuntėjas (toliau – registruotas siuntėjas) – asmuo, kuris šio įstatymo ir jį įgyvendinančių teisės aktų nustatyta tvarka y […]
27. Rūkomasis tabakas – šie produktai:
1) suplėšytas, supjaustytas ar kitaip susmulkintas ir suspaustas į briketus (kubelius) arba nesuspaustas tabakas, tinkamas rūkyti jo papildomai neapdorojus pramoniniu būd […]
2) mažmeninei prekybai skirtos tabako liekanos (tabako lapų liekanos ir šalutiniai produktai, gauti apdorojant tabaką ir gaminant tabako produktus), nepriskirtinos prie š […]
27^1. Saldikliai – kaip apibrėžta 2008 m. gruodžio 16 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 1333/2008 dėl maisto priedų su visais pakeitimais I priedo 1 pu […]
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
28. Neteko galios nuo 2023-02-13.
29. Supaprastintas akcizais apmokestinamų prekių vežimo dokumentas – dokumentas, kuriame yra svarbiausi akcizais apmokestinamų prekių vežimo dokumento rekvizitai, naudoja […]
30. Tarpiniai produktai – alkoholiniai gėrimai (įskaitant stiprintuosius pridėjus bet kokį kiekį etilo alkoholio), kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2204, 2205 arba 2206 pozicijose;
2) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 22 procentai;
3) jie nepriskirtini prie šio straipsnio 8, 20 ar 34 dalyse nurodytų gėrimų.
31. Trečioji valstybė – bet kuri teritorija, kuri nėra Europos Sąjungos teritorija, arba trečioji teritorija, kaip tai apibrėžta atitinkamai šio straipsnio 16 ir 32 dalys […]
32. Trečiosios teritorijos – finansų ministro patvirtintame sąraše nurodytos teritorijos, kuriose netaikomos šio įstatymo nuostatos.
33. Valstybė narė arba valstybės narės teritorija – atitinkamos Europos Sąjungos valstybės narės teritorija, kaip ji apibrėžta Sutarties dėl Europos Sąjungos veikimo 349  […]
34. Vynas iš šviežių vynuogių – ramus ir putojantis vynas iš šviežių vynuogių, kaip tai apibrėžta šio straipsnio 23 ir 24 dalyse.
35. Produktai, kurių dalį sudaro kitos negu tabakas medžiagos, bet kurie pagal kitus kriterijus atitinka šio straipsnio 10 dalyje nurodytus požymius, laikomi cigarais ir  […]
36. Produktai, kurie visiškai ar iš dalies pagaminti iš kitų negu tabakas medžiagų, bet pagal kitus kriterijus atitinka šio straipsnio 11, 18^1 ar 27 dalyje nurodytus pož […]
37. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokesčių administravimo įstatyme (toliau – Mokesčių administravimo  […]
38. Šiame įstatyme ir jo prieduose prekių kodai yra nurodyti pagal tų metų KN versiją, kuri nurodyta atitinkamoje Tarybos direktyvoje, nustatančioje atitinkamų prekių apm […]

### xd44d13e856d
Tool says: the number of a cited act differs.
Details: cituojamo akto data ar numeris nesutampa | number: 684

---

## Lietuvos Respublikos įstatymas dėl transeuropinio transporto tinklo įgyvendinimo paspartinimo
Citing article, whole:
6 straipsnis. Leidimo išdavimo procedūra
>>> 1. Baigęs teritorijų planavimo proceso rengimo etapo bendrųjų sprendinių formavimo stadiją ir atlikęs visų vertintų alternatyvų kaštų ir naudos analizę, taip pat daugiakriterę analizę, projekto rengėjas kreipiasi į teritorijų planavimo organizatorių su rašytiniu prašymu pritarti teritorijų planavimo dokumento rengimo etapo bendrųjų sprendinių formavimo stadijoje parengtos koncepcijos geriausiai alternatyvai. Sprendimas dėl geriausios alternatyvos priimamas vadovaujantis Aplinkos apsaugos įstatymo [[15 straipsnio 1 dalies]] nuostata.
2. Kai parengiami teritorijų planavimo dokumento konkretūs sprendiniai, projekto rengėjas iki šių sprendinių viešinimo pradžios paskirtajai institucijai pateikia šią informaciją ir (ar) dokumentus:
1) projekto teritorijų planavimo dokumento aiškinamąjį raštą ir brėžinius, kuriuose išdėstomi siūlomi teritorijų planavimo dokumento konkretūs sprendiniai;
2) poveikio kelių saugumui vertinimo išvadą, jeigu pagal teisės aktų reikalavimus šį vertinimą reikia atlikti;
3) pagal parengtus konkrečius sprendinius patikslintą teritorijų planavimo dokumento rengimo etapo bendrųjų sprendinių formavimo stadijoje parengtos koncepcijos geriausios alternatyvos, kuriai pritarė teritorijų planavimo organizatorius, kaštų ir naudos analizę.
3. Šio straipsnio 2 dalyje nurodytos informacijos ir (ar) dokumentų pateikimas paskirtajai institucijai laikomas leidimo išdavimo procedūros pradžia. Paskirtoji institucija įvertina pateiktą informaciją ir (ar) dokumentus ne vėliau kaip per 4 mėnesius. Ne vėliau kaip per 4 mėnesius nustačiusi, kad pateikta ne visa ar neišsami informacija ir (ar) dokumentai, paskirtoji institucija nustato terminą, per kurį turi būti pateikta papildoma informacija ir (ar) dokumentai ir kuris negali būti trumpesnis kaip 3 darbo dienos. Nepateikus papildomos informacijos ir (ar) dokumentų per nurodytą terminą, projekto rengėjo pateikta informacija ir (ar) dokumentai atmetami paskirtosios institucijos pagrįstu sprendimu.
4. Poveikio kelių saugumui vertinimas turi būti baigtas ir viešas visuomenės supažindinimas su planuojamos ūkinės veiklos poveikio aplinkai vertinimo ataskaita, vadovaujantis Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymo 11 straipsnio 3 dalies nuostatomis, turi būti atliktas iki to momento, kai teritorijų planavimo organizatorius nustato, kad teritorijų planavimo dokumento rengimo etapas yra baigtas ir pradedamos baigiamojo etapo procedūros. Poveikio aplinkai vertinimo ataskaitoje numatytos priemonės reikšmingam neigiamam poveikiui aplinkai išvengti, sumažinti, kompensuoti ir (ar) atkurti tai, kas pažeista, gali būti detalizuojamos, nenumatant esminių pakeitimų, projektinių pasiūlymų ir (ar) statybos projekto rengimo metu.
5. Teisės vykdyti statybos darbus įgijimas Statybos įstatymo nustatyta tvarka laikomas leidimo išdavimo procedūros pabaiga.
6. Leidimo išdavimo procedūroje dalyvaujantys viešojo administravimo subjektai ne vėliau kaip per 3 darbo dienas nuo administracinių paslaugų suteikimo ir administracinių sprendimų priėmimo dienos praneša paskirtajai institucijai, kad buvo išduoti reikiami leidimai ar priimti administraciniai sprendimai arba kad buvo priimtas sprendimas dėl leidimo išdavimo.

Cited law (Lietuvos Respublikos aplinkos apsaugos įstatymas), 15 straipsnis today:
15 straipsnis. Ūkinės veiklos, galinčios daryti poveikį aplinkai, planavimas ir leidimų išdavimas
¶1 Planuojant vykdyti ūkinę veiklą, kuriai reikia atlikti Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nustatytas procedūras, negali būti priimami iš anksto alternatyvų pasirinkimą apribojantys sprendimai dėl šios veiklos – galimos alternatyvos nagrinėjamos ir tinkamiausia (-ios) pasirenkama (-os) atliekant strateginio pasekmių aplinkai vertinimo ir (ar) planuojamos ūkinės veiklos poveikio aplinkai vertinimo (toliau šiame straipsnyje – poveikio aplinkai vertinimas) procedūras.
¶2 Valstybės institucijos ir savivaldybės meras ar jo įgaliotas savivaldybės administracijos direktorius, Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nus […]
¶3 Ūkinei veiklai, kuriai turi būti atliktos Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nustatytos procedūros, įstatymuose įtvirtinti leidimai (statybą  […]
¶4 Jeigu fizinis asmuo, juridinis asmuo ar jo padalinys (įskaitant užsienio valstybės juridinį asmenį ar kitą organizaciją, taip pat jų padalinį) (toliau šiame straipsnyje,  […]
¶5 Šio straipsnio trečiojoje dalyje nurodytų leidimų turinys ir ūkinės veiklos vykdymo ir (ar) ūkinės veiklos užbaigimo sąlygos, jeigu jos nustatomos leidimuose, turi atitik […]
¶6 Šio straipsnio trečiojoje dalyje nurodytuose leidimuose ar prie įrenginio registracijos duomenų pateikiama nuoroda į atsakingosios institucijos paviešintą sprendimą dėl p […]
¶7 Planuojantis, vykdantis ar užbaigiantis ūkinę veiklą fizinis ar juridinis asmuo privalo užtikrinti, kad pasirengimo vykdyti planuojamą ūkinę veiklą ir (ar) ūkinės veiklos […]
¶8 Fizinis ar juridinis asmuo, rengiantis Lietuvos Respublikos statybos įstatyme nurodytus statinių, kuriuose planuojama vykdyti ūkinę veiklą, galinčią daryti poveikį aplink […]
¶9 Statybos įstatyme nurodytos valstybės institucijos, nagrinėjusios poveikio aplinkai vertinimo dokumentus ar atrankos informaciją, ir savivaldybės administracija, tikrinda […]
1) nepasibaigęs sprendimo dėl poveikio aplinkai arba atrankos išvados galiojimo terminas;
2) projektiniai pasiūlymai atitinka sprendime dėl poveikio aplinkai arba atrankos išvadoje įrašytos ūkinės veiklos mastą, fizines ir technines charakteristikas;
3) projektiniai pasiūlymai atitinka aplinkos apsaugą reglamentuojančių teisės aktų reikalavimus.
¶10 Valstybės ir savivaldybės institucija ir įstaiga, planuojamai ūkinei veiklai, kuriai atliktas poveikio aplinkai vertinimas, išdavusi ar pakeitusi šio straipsnio trečiojoj […]
¶11 Vyriausybės įgaliota aplinkos apsaugos institucija, koordinuojanti tarpvalstybinio poveikio aplinkai vertinimo procesą, gavusi šio straipsnio dešimtojoje dalyje nurodytą  […]
¶12 Jeigu tarpvalstybinio poveikio aplinkai vertinimo metu, vadovaujantis Espo konvencijos 7 straipsnio 1 dalimi, su tarpvalstybinio poveikio aplinkai vertinimo procedūrose d […]
13. Neteko galios nuo 2025-11-01
14. Neteko galios nuo 2025-11-01

### c55b9cb65b38
Tool says: the cited place does not exist in the other law.
Details: „15 straipsnio 1 dalies“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 15 str. 1 d.
Reference: „15 straipsnio 1 dalies“ at 6 str. 1 d.

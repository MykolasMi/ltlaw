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

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
594 straipsnis. Tyrimo veiksmų eigos ir rezultatų fiksavimas
>>> 1. Atliekant šio kodekso 593 straipsnio 1 dalies 1, 2, 3, 4, 5 ir 6 punktuose nurodytus tyrimo veiksmus, rašomi tyrimo veiksmų protokolai, išskyrus šio straipsnio [[6 dalyje]] nurodytą atvejį. Be to, tyrimo veiksmų metu gali būti fotografuojama, filmuojama, daromas garso ir vaizdo įrašas, daromi pėdsakų atspaudai ir išliejos, sudaromi planai ir schemos ir naudojami kitokie fiksavimo būdai.
2. Administracinėn atsakomybėn traukiamo asmens, nukentėjusiojo, liudytojo apklausa gali būti atliekama naudojantis informacinėmis ir elektroninių ryšių technologijomis (per vaizdo konferencijas, telekonferencijas ar kitaip). Kai apklausa atliekama naudojantis informacinėmis ir elektroninių ryšių technologijomis (per vaizdo konferencijas, telekonferencijas ar kitaip), privaloma daryti garso ir vaizdo įrašą, kuris pridedamas prie apklausos protokolo. Apklausos protokole parodymai nefiksuojami, o nurodomi apklausos atlikimo laikas, apklausą atlikęs pareigūnas ir apklausto asmens duomenys.
3. Tyrimo veiksmo protokolą rašo tyrimo veiksmą atliekantis arba jam padedantis asmuo tyrimo veiksmo metu arba tuojau pat jį pabaigus. Protokole turi būti nurodyta tyrimo veiksmo atlikimo vieta ir laikas (data ir valanda), tyrimo veiksmą atliekantis asmuo, jam padedantis asmuo ir visi asmenys, kurie dalyvauja ar kurių akivaizdoje tai atliekama, apklaustų asmenų parodymai arba kitų tyrimo veiksmų aprašymas ir rezultatai, asmenų, kurie dalyvavo atliekant tyrimo veiksmą ar kurių akivaizdoje jis atliktas, pareiškimai. Kai atliekant tyrimo veiksmą buvo panaudotos techninės priemonės, protokole turi būti nurodytos jų naudojimo sąlygos ir tvarka.
4. Tyrimo veiksmo protokolą pasirašo tyrimo veiksmą atlikęs asmuo, protokolą surašęs asmuo ir visi kiti atliekant tyrimo veiksmą dalyvavę asmenys. Apie tai, kad dalyvavęs atliekant tyrimo veiksmą asmuo atsisako pasirašyti tyrimo veiksmo protokolą arba dėl fizinių trūkumų ar kitokių priežasčių negali jo pasirašyti, pažymima protokole ir tyrimo veiksmą atlikęs asmuo tai patvirtina parašu. Tyrimo veiksmo, kuris atliktas šio straipsnio 2 dalyje nustatyta tvarka, protokolą pasirašo tik jį surašęs asmuo.
5. Tyrimo veiksmo protokole daromi pakeitimai, taisymai ir papildymai turi būti aptariami ir patvirtinami surašant protokolą dalyvavusių asmenų parašais.
6. Nuotraukos, negatyvai, skaitmeninės informacijos laikmenos, garso ir vaizdo įrašai ir kiti techninių priemonių panaudojimo atliekant tyrimo veiksmus rezultatai yra tyrimo veiksmo protokolo priedai, o šio straipsnio 7 dalyje numatytu atveju – administracinio nusižengimo protokolo priedai.
7. Kai administracinio nusižengimo protokolas surašomas tyrimo veiksmų atlikimo metu ar tuoj pat po jų, gali būti nerašomas atskiras tyrimo veiksmų protokolas, o apie tyrimo veiksmų atlikimą įrašoma administracinio nusižengimo protokole, tačiau šis įrašas turi atitikti šio straipsnio reikalavimus.
XXX SKYRIUS
ADMINISTRACINIŲ NUSIŽENGIMŲ TEISENOS UŽTIKRINIMO PRIEVARTOS PRIEMONĖS

Cited place: in the same article, shown above.

OLDER EDITION (2016-03-26) of the cited article:
594 straipsnis. Tyrimo veiksmų eigos ir rezultatų fiksavimas
1. Atliekant šio kodekso 593 straipsnio 1 dalies 1, 2, 3, 4, 5 ir 6 punktuose nurodytus tyrimo veiksmus, rašomi tyrimo veiksmų protokolai, išskyrus šio straipsnio 6 dalyje nurodytą atvejį. Be to, tyrimo veiksmų metu gali būti fotografuojama, filmuojama, daromas garso ir vaizdo įrašas, daromi pėdsakų atspaudai ir išliejos, sudaromi planai ir schemos ir naudojami kitokie fiksavimo būdai.
2. Tyrimo veiksmo protokolą rašo tyrimo veiksmą atliekantis arba jam padedantis asmuo tyrimo veiksmo metu arba tuojau pat jį pabaigus. Protokole turi būti nurodyta tyrimo veiksmo atlikimo vieta ir laikas (data ir valanda), tyrimo veiksmą atliekantis asmuo, jam padedantis asmuo ir visi asmenys, kurie dalyvauja ar kurių akivaizdoje tai atliekama, apklaustų asmenų parodymai arba kitų tyrimo veiksmų aprašymas ir rezultatai, asmenų, kurie dalyvavo atliekant tyrimo veiksmą ar kurių akivaizdoje jis atliktas, pareiškimai. Kai atliekant tyrimo veiksmą buvo panaudotos techninės priemonės, protokole turi būti nurodytos jų naudojimo sąlygos ir tvarka.
3. Tyrimo veiksmo protokolą pasirašo tyrimo veiksmą atlikęs asmuo, protokolą surašęs asmuo ir visi kiti atliekant tyrimo veiksmą dalyvavę asmenys. Apie tai, kad dalyvavęs atliekant tyrimo veiksmą asmuo atsisako pasirašyti tyrimo veiksmo protokolą arba dėl fizinių trūkumų ar kitokių priežasčių negali jo pasirašyti, pažymima protokole ir tyrimo veiksmą atlikęs asmuo tai patvirtina parašu.
4. Tyrimo veiksmo protokole daromi pakeitimai, taisymai ir papildymai turi būti aptariami ir patvirtinami surašant protokolą dalyvavusių asmenų parašais.
5. Nuotraukos, negatyvai, skaitmeninės informacijos laikmenos, garso ir vaizdo įrašai ir kiti techninių priemonių panaudojimo atliekant tyrimo veiksmus rezultatai yra tyrimo veiksmo protokolo priedai, o šio straipsnio 6 dalyje numatytu atveju – administracinio nusižengimo protokolo priedai.
6. Kai administracinio nusižengimo protokolas surašomas tyrimo veiksmų atlikimo metu ar tuoj pat po jų, gali būti nerašomas atskiras tyrimo veiksmų protokolas, o apie tyrimo veiksmų atlikimą įrašoma administracinio nusižengimo protokole, tačiau šis įrašas turi atitikti šio straipsnio reikalavimus.
XXX SKYRIUS
ADMINISTRACINIŲ NUSIŽENGIMŲ TEISENOS UŽTIKRINIMO PRIEVARTOS PRIEMONĖS

OLDER EDITION (2016-03-26) of the citing provision (594 str. 1 d.):
1. Atliekant šio kodekso 593 straipsnio 1 dalies 1, 2, 3, 4, 5 ir 6 punktuose nurodytus tyrimo veiksmus, rašomi tyrimo veiksmų protokolai, išskyrus šio straipsnio 6 dalyje nurodytą atvejį. Be to, tyrimo veiksmų metu gali būti fotografuojama, filmuojama, daromas garso ir vaizdo įrašas, daromi pėdsakų atspaudai ir išliejos, sudaromi planai ir schemos ir naudojami kitokie fiksavimo būdai.

### 3706a6617887
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „6 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 594 str. 6 d., bet tekstas, kuris ten buvo 2016-03-26 redakcijoje, dabar yra 594 str. 7 d.
Reference: „6 dalyje“ at 594 str. 1 d.

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, whole:
9 straipsnis. Ginčų ir skundų (prašymų) nagrinėjimo tvarka
1. Asmens, viešai siūlančio ar prašančio įtraukti į prekybą kriptoturtą, kuris nėra su turtu susieti žetonai arba elektroninių pinigų žetonai, klientas, su turtu susietų žetonų ar elektroninių pinigų žetonų turėtojas, kriptoturto paslaugų teikėjo klientas, manydami, kad asmuo, kuris viešai siūlo ar prašo įtraukti į prekybą kriptoturtą, kuris nėra su turtu susieti žetonai arba elektroninių pinigų žetonai, su turtu susietų žetonų ar elektroninių pinigų žetonų emitentas ar kriptoturto paslaugų teikėjas pažeidė jo teises ar teisėtus interesus, turi teisę kreiptis į teismą arba jeigu asmens, viešai siūlančio ar prašančio įtraukti į prekybą kriptoturtą, kuris nėra su turtu susieti žetonai arba elektroninių pinigų žetonai, klientas, su turtu susietų žetonų ar elektroninių pinigų žetonų turėtojas ar kriptoturto paslaugų teikėjo klientas yra vartotojas – į vartojimo ginčus ne teismo tvarka nagrinėjančią instituciją Lietuvos banko įstatymo ir Lietuvos Respublikos vartotojų teisių apsaugos įstatymo nustatyta tvarka.
>>> 2. Su turtu susietų žetonų emitentas ir kriptoturto paslaugų teikėjas privalo Reglamento (ES) 2023/1114, šio įstatymo, jo įgyvendinamųjų teisės aktų ir priežiūros institucijos nustatyta tvarka nagrinėti klientų ir kitų susijusių asmenų skundus (prašymus), susijusius su su turtu susietų žetonų leidimu arba su teikiamomis kriptoturto paslaugomis (toliau šioje dalyje – skundai). Su turtu susietų žetonų emitentas ir kriptoturto paslaugų teikėjas privalo išnagrinėti rašytinį kliento ar kito susijusio asmens skundą ir ne vėliau kaip per 15 darbo dienų nuo skundo gavimo dienos pateikti išsamų, motyvuotą, dokumentais pagrįstą atsakymą raštu popieriuje ar naudodama kitą patvariąją laikmeną, jeigu dėl to susitarė klientas ar kitas susijęs asmuo ir bendrovė. Išskirtiniais atvejais, kai dėl priežasčių, kurių bendrovė negali kontroliuoti, atsakymo neįmanoma pateikti per 15 darbo dienų, ji turi išsiųsti klientui ar kitam susijusiam asmeniui negalutinį atsakymą aiškiai nurodydama atsakymo į skundą vėlavimo priežastis ir terminą, iki kurio klientas ar kitas susijęs asmuo gaus galutinį atsakymą. Bet kuriuo atveju galutinio atsakymo pateikimo terminas negali būti ilgesnis negu 35 darbo dienos nuo skundo gavimo dienos. Bendrovė klientų ir kitų susijusių asmenų skundus nagrinėja neatlygintinai.
III SKYRIUS
PRIEŽIŪROS INSTITUCIJOS TEISĖS IR ĮGALIOJIMAI

### x541372cb79c
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: su

---

## Lietuvos Respublikos kilnojamųjų kultūros vertybių apsaugos įstatymas
Citing article, whole:
5 straipsnis. Valstybinė kilnojamųjų kultūros vertybių apskaita
1. Šio įstatymo 3 straipsnyje išvardyti kilnojamieji daiktai teisės aktų nustatyta tvarka gali būti įtraukiami į valstybinę kilnojamųjų kultūros vertybių apskaitą, kurią sudaro:
1) muziejų ir bibliotekų kilnojamųjų kultūros vertybių apskaitos dokumentai;
2) Nacionalinio dokumentų fondo apskaitos dokumentai;
3) Kultūros vertybių registras.
2. Kilnojamųjų kultūros vertybių, saugomų muziejuose ir bibliotekose, apskaitos tvarką nustato kultūros ministras.
3. Dokumentų, kurie yra kilnojamosios kultūros vertybės ir priklauso Nacionaliniam dokumentų fondui, apskaitą ir saugojimą reglamentuoja Dokumentų ir archyvų įstatymas ir kiti teisės aktai.
>>> 4. Kultūros vertybių registras tvarkomas Valstybės registrų įstatymo, Nekilnojamojo kultūros paveldo apsaugos įstatymo, šio įstatymo, Kultūros vertybių registro nuostatų, kuriuos tvirtina Vyriausybė, ir kitų teisės aktų nustatyta tvarka. Vadovaujančioji Kultūros vertybių registro tvarkymo įstaiga yra Kultūros ministerija, o tvarkymo įstaiga – Kultūros paveldo departamentas.
5. Jeigu kilnojamoji kultūros vertybė negrąžinamai išvežama iš Lietuvos Respublikos pagal tarptautines sutartis šio įstatymo 14 straipsnyje nustatytais atvejais, iš valstybinės apskaitos ji neišbraukiama, tačiau jai nebetaikomi šio įstatymo apsaugos reikalavimai, o duomenys apie ją saugomi duomenų bazės archyve neterminuotai.

### 05985bd01611
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2012-01-01: Lietuvos Respublikos valstybės registrų įstatymas
Register: the cited law is not in force since 2012-01-01.

---

## Lietuvos Respublikos viešojo administravimo įstatymas
Citing article, whole:
34 straipsnis. Ūkio subjektų informavimas
1. Lietuvos Respublikos ekonomikos ir inovacijų ministerija interneto svetainėje skelbia interaktyvų Vyriausybės patvirtintą ūkio subjektų veiklos priežiūrą atliekančių subjektų sąrašą.
2. Ūkio subjektų veiklos priežiūrą atliekantis subjektas savo interneto svetainėje skelbia:
1) nacionalinių, Europos Sąjungos ir kitų tarptautinių teisės aktų, nustatančių atitinkamą ūkio subjektų veiklos priežiūrą bei poveikio priemonių taikymą, įtvirtinančių ūkio subjektų veiklos priežiūrą atliekančio subjekto įgaliojimus, interaktyvų sąrašą;
2) informaciją apie pagrindinius atitinkamos srities ūkio subjektų veiklos priežiūros reikalavimus;
3) ūkio subjektų veiklos priežiūrą atliekančio subjekto priimtų sprendimų apskundimo tvarką;
4) ūkio subjektų veiklos priežiūrą atliekančio subjekto konsultacijas, informaciją apie konsultavimą ir kitos metodinės pagalbos teikimą;
>>> 5) šio įstatymo [[33 straipsnio 2 dalies 1 ir 2 punktuose]] nurodytas taisykles, patvirtintą patikrinimų planą ir jo pakeitimus, 31 straipsnio 3 dalies 1, 2, 3 ir 5 punktuose nurodytą informaciją.

Cited law (Lietuvos Respublikos viešojo administravimo įstatymas), 33 straipsnis today:
33 straipsnis. Ūkio subjektų veiklos patikrinimai
1. Ūkio subjektų veiklos patikrinimai gali būti planiniai ir neplaniniai. Planiniu patikrinimu laikomas ūkio subjekto veiklos patikrinimas, apie kurį ūkio subjektas iš an […]
2. Ūkio subjektų veiklos patikrinimai gali būti atliekami taikant kontrolinio pirkimo metodą, kai tokią ūkio subjektų veiklos priežiūrą atliekančio subjekto teisę nustato Lietuvos Respublikos įstatymai ar Europos Sąjungos tiesiogiai taikomi teisės aktai. Kontroliniai pirkimai atliekami iš anksto neinformavus ūkio subjekto. Ūkio subjektų veiklos priežiūrą atliekančio subjekto sprendimas atlikti kontrolinį pirkimą ūkio subjektui turi būti pateiktas iš karto po atlikto kontrolinio pirkimo, bet ne vėliau kaip per vieną darbo dieną nuo įsigytų prekių ar paslaugų gavimo dienos.
3. Ūkio subjektų veiklos priežiūrą atliekantis subjektas tvirtina:
1) ūkio subjektų planinių patikrinimų plano sudarymo kriterijus, planinių patikrinimų atlikimo tvarką ir trukmę nustatančias taisykles, planinių patikrinimų planą (toliau […]
2) neplaninių patikrinimų atlikimo tvarką ir trukmę nustatančias taisykles (toliau – neplaninių patikrinimų taisyklės);
3) kontrolinių pirkimų organizavimo ir atlikimo tvarką nustatančias taisykles.
4. Ūkio subjektų veiklos priežiūrą atliekantys subjektai savo veiklą organizuoja taip, kad patikrinimų planas būtų įgyvendintas. Patikrinimų plano keitimas galimas tik tu […]
5. Patvirtintas patikrinimų planas ir jo pakeitimai ne vėliau kaip per 3 darbo dienas po patikrinimų plano patvirtinimo ar jo pakeitimo visuomenės ir ūkio subjekto inform […]
6. Ūkio subjektų veiklos priežiūrą atliekantis subjektas, prieš pradėdamas ūkio subjekto veiklos planinį patikrinimą, likus ne mažiau kaip 10 darbo dienų, privalo ūkio su […]
7. Pirmaisiais metais po ūkio subjekto veiklos, dėl kurios atliekamas veiklos patikrinimas, pradžios šiam ūkio subjektui už patikrinimo metu nustatytus teisės aktų reikal […]
8. Ūkio subjekto pirmaisiais veiklos metais laikomas ne trumpesnis kaip 12 mėnesių terminas, skaičiuojamas nuo ūkio subjekto veiklos pradžios momento, kuris nustatomas re […]
1) ūkio subjekto duomenys teisės aktų nustatytais pagrindais ir tvarka įregistruojami informacinėse sistemose;
2) kai ūkio subjekto vykdoma veikla licencijuojama – nuo licencijos įsigaliojimo datos;
3) ūkio subjektas faktiškai pradėjo vykdyti ūkio subjektų veiklos priežiūrą atliekančio subjekto prižiūrimą ūkinę veiklą ir institucija tai gali pagrįsti turima informaci […]
4) ūkio subjektas priežiūros institucijai praneša apie savo vykdomos veiklos pradžią.
9. Remiantis šio straipsnio 8 dalyje nurodytais kriterijais, ūkio subjekto veiklos pradžios momentas konkrečioje prižiūrimoje veiklos srityje nustatomas ūkio subjektų vei […]
10. Ūkio subjektų veiklos priežiūrą atliekantis subjektas po licencijos išdavimo 6 mėnesius neatlieka ūkio subjekto licencijuojamos veiklos planinių patikrinimų, išskyrus […]
11. Vienu metu gali būti atliekami ne daugiau kaip du ūkio subjekto veiklos planiniai patikrinimai. Ūkio subjektų veiklos priežiūrą atliekantys subjektai, kurių priežiūro […]
12. Ūkio subjekto veiklos neplaninis patikrinimas atliekamas, kai ūkio subjektų veiklos priežiūrą atliekantis subjektas priima motyvuotą sprendimą atlikti šį patikrinimą. […]
13. Ūkio subjekto veiklos neplaninis patikrinimas gali būti atliekamas:
1) gavus viešojo administravimo subjekto rašytinį motyvuotą prašymą ar pavedimą atlikti ūkio subjekto veiklos patikrinimą ar kitos valstybės kompetentingos institucijos p […]
2) įvertinus riziką, susijusią su ūkio subjekto galimai daromais teisės aktų reikalavimų pažeidimais, kurie gali kelti grėsmę teisės normų saugomoms vertybėms;
3) turint įtarimų, kad iš anksto informuotas apie patikrinimą ūkio subjektas gali slėpti vykdomą neteisėtą veiklą ar sunaikinti patikrinimui reikalingus dokumentus, objek […]
4) gavus skundą dėl ūkio subjekto veiksmų ar neveikimo, kai įvertinus turimą informaciją kyla pagrįstų įtarimų, kad ūkio subjekto veikla gali kelti grėsmę teisės normų sa […]
5) siekiant užtikrinti, kad buvo pašalinti ūkio subjekto veiklos ankstesnio patikrinimo metu nustatyti teisės aktų reikalavimų pažeidimai ir įgyvendinti priimti sprendima […]
6) jeigu neplaninio patikrinimo atlikimo pagrindą nustato kitas ūkio subjektų veiklos priežiūrą reglamentuojantis įstatymas ir (ar) Europos Sąjungos teisės aktas.
14. Informacija apie atliekamą ūkio subjekto veiklos patikrinimą su patikrinimu nesusijusiems asmenims negali būti teikiama tol, kol patikrinimas nėra baigtas, išskyrus a […]

### 8f7ea7e7577e
Tool says: the cited place does not exist in the same law.
Details: „33 straipsnio 2 dalies 1 ir 2 punktuose“ → Lietuvos Respublikos viešojo administravimo įstatymas 33 str. 2 d. 1 p.
Reference: „33 straipsnio 2 dalies 1 ir 2 punktuose“ at 34 str. 2 d. 5 p.

### bebeaaf9fb0c
Tool says: the cited place does not exist in the same law.
Details: „33 straipsnio 2 dalies 1 ir 2 punktuose“ → Lietuvos Respublikos viešojo administravimo įstatymas 33 str. 2 d. 2 p.
Reference: „33 straipsnio 2 dalies 1 ir 2 punktuose“ at 34 str. 2 d. 5 p.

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

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
24 straipsnis. Lygtinio paleidimo iš laisvės atėmimo vietų taikymas
1. Asmenims, lygtinai paleistiems iš laisvės atėmimo vietų pagal senojo Baudžiamojo kodekso 54^2 ar 54^3 straipsnį, nustatyti įpareigojimai, pareigos ir draudimai vykdomi ir po Bausmių vykdymo kodekso įsigaliojimo, kol pasibaigs paskirtos bausmės laikas.
2. Jeigu asmuo, lygtinai paleistas iš laisvės atėmimo vietos pagal senojo Baudžiamojo kodekso 54^3 straipsnį, per paskirtos bausmės laiką po naujojo Baudžiamojo kodekso ir Bausmių vykdymo kodekso įsigaliojimo neatlygina likusios nusikaltimu padarytos materialinės žalos dalies, teismas šį asmenį pasiunčia atlikti likusią laisvės atėmimo bausmės dalį.
>>> 3. Jeigu asmuo, lygtinai paleistas iš laisvės atėmimo vietos pagal senojo Baudžiamojo kodekso [[54^2 ar 54^3 straipsnį]], per neatliktos bausmės dalies laiką po naujojo Baudžiamojo kodekso ir Bausmių vykdymo kodekso įsigaliojimo padaro naują nusikalstamą veiką, teismas šiam asmeniui bausmę skiria vadovaudamasis naujojo Baudžiamojo kodekso 64 straipsnio taisyklėmis.

### 1d52437b0ad5
Tool says: the reference is older than the law that has this title today.
Details: „54^2 ar 54^3 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 54^2
Reference: „54^2 ar 54^3 straipsnį“ at 24 str. 3 d.

---

## Lietuvos Respublikos profesinių pensijų kaupimo įstatymas
Citing article, whole:
36 straipsnis. Pensijų fondo valdymas ir pensijų fondo valdymo sutartis
>>> 1. Pensijų fondo valdymas turi būti perduotas vienam pensijų fondo valdytojui pagal pensijų fondo valdymo sutartį, suderintą su priežiūros institucija. Tokiu pensijų asociacijos pensijų fondų valdytoju gali būti investicijų valdytojai, įsteigti ir veikiantys bet kurioje valstybėje narėje ir tinkamai įgalioti veikti, kaip tai numatyta 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyvoje 2009/65/EB dėl įstatymų ir kitų teisės aktų, susijusių su kolektyvinio investavimo į perleidžiamus vertybinius popierius subjektais (KIPVPS), derinimo su paskutiniais pakeitimais, padarytais 2014 m. liepos 23 d. Europos Parlamento ir Tarybos direktyva 2014/91/ES (OL 2009 L 302, p. 32), 2009 m. lapkričio 25 d. Europos Parlamento ir Tarybos direktyvoje 2009/138/EB dėl draudimo ir perdraudimo veiklos pradėjimo ir jos vykdymo (Mokumas II) (OL 2009 L 335, p. 1), 2011 m. birželio 8 d. Europos Parlamento ir Tarybos direktyvoje 2011/61/ES dėl alternatyvaus investavimo fondų valdytojų, kuria iš dalies keičiami direktyvos 2003/41/EB ir 2009/65/EB bei reglamentai (EB) Nr. 1060/2009 ir (ES) Nr. 1095/2010 (OL 2011 L 174, p. 1), 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyvoje 2013/36/ES dėl galimybės verstis kredito įstaigų veikla ir dėl riziką ribojančios kredito įstaigų ir investicinių įmonių priežiūros, kuria iš dalies keičiama Direktyva 2002/87/EB ir panaikinamos direktyvos 2006/48/EB bei 2006/49/EB (OL 2013 L 176, p. 338), 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyvoje 2014/65/ES dėl finansinių priemonių rinkų, kuria iš dalies keičiamos Direktyva 2002/92/EB ir Direktyva 2011/61/ES (OL 2014 L 173, p. 349), ir analogiški subjektai.
2. Pensijų fondo valdytoju negali būti profesinių pensijų turto saugotojas, išskyrus šio įstatymo 39 straipsnyje numatytą atvejį.
3. Pensijų fondo valdymo sutartyje turi būti nurodyta:
1) pensijų fondo valdytojo pavadinimas, buveinė, pensijų asociacijos pavadinimas, jos atstovo (atstovų) vardas (vardai), pavardė (pavardės), įgaliojimų pagrindas;
2) investicinės veiklos tikslai ir būdai, maksimali rizika;
3) pensijų fondo valdytojo teisės ir pareigos;
4) atlyginimo pensijų fondo valdytojui apskaičiavimo metodika, dydis ir mokėjimo tvarka;
5) kitų pensijų fondo valdymo išlaidų baigtinis sąrašas ir apskaičiavimo metodika;
6) pensijų fondo valdytojo įgaliojimai palaikant santykius su profesinių pensijų turto saugotoju ir kitomis institucijomis;
7) keitimosi informacija tvarka ir terminai;
8) pavedamo valdyti profesinių pensijų turto dydis, investicijų portfelio sudėtis, rinkos vertė;
9) atsakomybė už įsipareigojimų nevykdymą;
10) sutarties nutraukimo sąlygos ir tvarka.
4. Pensijų fondo valdymo sutartis gali būti pakeista tik tuo atveju, kai tam iš anksto pritaria priežiūros institucija savo nustatyta tvarka.

### xf60d17f9f20
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2014-05-15, key: ['EU', 'direktyv', '2014/65'], issuer: eb ol l p, dates: {'2014-05-14': 5, '2014-05-15': 3}

---

## Lietuvos Respublikos žemės įstatymas
Citing article, whole:
64 straipsnis. Atsakomybės už šio įstatymo 54, 55, 56, 57, 58, 59, 60, 61, 62 ir 63 straipsniuose nurodytus pažeidimus taikymas, šių pažeidimų nagrinėjimo tvarka
1. Atsakomybė už šio įstatymo 56 straipsnio, išskyrus šio straipsnio 2 dalyje nurodytą atvejį, ir 61 straipsnio 1–6 dalyse nurodytus pažeidimus taikoma ir juridinių asmenų padaliniams, kitoms užsienio organizacijoms ir jų padaliniams; šie pažeidimai nagrinėjami, priimti spendimai skundžiami ir vykdomi tokia pačia tvarka kaip atitinkamuose Lietuvos Respublikos administracinių nusižengimų kodekso straipsniuose nurodyti administraciniai nusižengimai. Valstybinės teritorijų planavimo ir statybos inspekcijos pareigūnai pradeda šioje dalyje nurodytų pažeidimų teiseną, atlieka tyrimą ir surašo protokolus, nutarimus ir kitus bylos dokumentus, kurių formą tvirtina Valstybinės teritorijų planavimo ir statybos inspekcijos vadovas.
2. Atsakomybė už šio įstatymo 56 straipsnio, kai valstybinis geodezinis punktas sunaikinamas arba sugadinamas vykdant geodezijos ir kartografijos darbus, 62 ir 63 straipsniuose nurodytus pažeidimus taikoma ir juridinių asmenų padaliniams, kitoms užsienio organizacijoms ir jų padaliniams; šie pažeidimai nagrinėjami, priimti spendimai skundžiami ir vykdomi tokia pačia tvarka kaip atitinkamuose Administracinių nusižengimų kodekso straipsniuose nurodyti administraciniai nusižengimai. Nacionalinės žemės tarnybos darbuotojai pradeda šioje dalyje nurodytų pažeidimų teiseną, atlieka tyrimą ir surašo protokolus, nutarimus ir kitus bylos dokumentus, kurių formą tvirtina Nacionalinės žemės tarnybos vadovas.
>>> 3. Atsakomybė už šio įstatymo [[54, 55 ir 59 straipsniuose]] nurodytus pažeidimus taikoma ir juridinių asmenų padaliniams, kitoms užsienio organizacijoms ir jų padaliniams; šie pažeidimai nagrinėjami, priimti spendimai skundžiami ir vykdomi tokia pačia tvarka kaip atitinkamuose Administracinių nusižengimų kodekso straipsniuose nurodyti administraciniai nusižengimai. Valstybinės teritorijų planavimo ir statybos inspekcijos pareigūnai ar valstybinių miškų apsaugos pareigūnai pradeda šioje dalyje nurodytų pažeidimų teiseną, atlieka tyrimą ir surašo protokolus, nutarimus ir kitus bylos dokumentus, kurių formą tvirtina Valstybinės teritorijų planavimo ir statybos inspekcijos, Valstybinių miškų urėdijos vadovai.
4. Atsakomybė už šio įstatymo 57, 58 ir 60 straipsniuose nurodytus pažeidimus taikoma ir juridinių asmenų padaliniams, kitoms užsienio organizacijoms ir jų padaliniams; šie pažeidimai nagrinėjami, priimti spendimai skundžiami ir vykdomi tokia pačia tvarka kaip atitinkamuose Administracinių nusižengimų kodekso straipsniuose nurodyti administraciniai nusižengimai. Aplinkos apsaugos valstybinės kontrolės pareigūnai pradeda šioje dalyje nurodytų pažeidimų teiseną, atlieka tyrimą ir surašo protokolus, nutarimus ir kitus bylos dokumentus, kurių formą tvirtina Aplinkos apsaugos departamento prie Aplinkos ministerijos vadovas.
5. Atsakomybė už šio įstatymo 61 straipsnio 7 dalyje nurodytą pažeidimą taikoma ir juridinių asmenų padaliniams, kitoms užsienio organizacijoms ir jų padaliniams; šis pažeidimas nagrinėjamas, priimtas spendimas skundžiamas ir vykdomas tokia pačia tvarka kaip atitinkamame Administracinių nusižengimų kodekso straipsnyje nurodytas administracinis nusižengimas. Savivaldybių administracijų pareigūnai pradeda šioje dalyje nurodyto pažeidimo teiseną, atlieka tyrimą ir surašo protokolus, nutarimus ir kitus bylos dokumentus, kurių formą tvirtina savivaldybės meras.
XI SKYRIUS
BAIGIAMOSIOS NUOSTATOS

Cited law (Lietuvos Respublikos žemės įstatymas), 55 straipsnis today:
55 straipsnis. Neteko galios nuo 2026-05-01
¶1 Straipsnio naikinimas:

### 128c99e8299f
Tool says: the cited place of the same law has been repealed.
Details: „54, 55 ir 59 straipsniuose“ → Lietuvos Respublikos žemės įstatymas 55
Reference: „54, 55 ir 59 straipsniuose“ at 64 str. 3 d.

---

## Lietuvos Respublikos notariato įstatymas
Citing article, whole:
6 straipsnis. Notarų skaičius, jų buveinė ir veiklos teritorija
¶1 Notarų skaičių, jų buveinę ir veiklos teritoriją nustato Lietuvos Respublikos teisingumo ministras pagal savo tvirtinamą notarų skaičiaus, jų buveinių ir veiklos teritorijos nustatymo metodiką. Konkrečias notaro veiklos teritorijoje esančias gyvenamąsias vietoves ir (ar) adresus turto paveldėjimo atvejais priskiria Notarų rūmai pagal Notarų rūmų prezidiumo patvirtintą tvarką. Notarų skaičius nustatomas atsižvelgiant į gyventojų skaičių konkrečioje savivaldybėje ir praėjusių dvejų kalendorinių metų notaro pajamų konkrečioje savivaldybėje statistinį vidurkį. Poreikį, susijusį su notarų skaičiumi ir jų veiklos teritorija, Lietuvos Respublikos teisingumo ministerija įvertina kiekvienais kalendoriniais metais iki spalio 1 dienos.
>>> ¶2 Notaro darbo vieta yra notaro biuras. Notaro biuras nėra civilinių teisinių santykių, įskaitant komercinę ūkinę veiklą, subjektas. Notarų biurai steigiami Notarų rūmų prezidiumo nutarimu. Vienas notaras gali turėti vieną notaro biurą. Du ir daugiau notarų, einančių notaro pareigas toje pačioje savivaldybėje ar savivaldybėse, kurių centras yra tame pačiame mieste, gali turėti vieną bendrą notarų biurą. Dėl bendro notarų biuro darbo organizavimo ir veiklos notarai sudaro sutartį. Kiekvienas notaras, dirbantis bendrame notarų biure, notarinius veiksmus atlieka savo vardu ir asmeniškai atsako už savo pareigų atlikimą. Notarų rūmų prezidiumo nutarimas dėl notaro biuro steigimo gali būti skundžiamas Lietuvos Respublikos teisingumo ministrui.
¶3 Reikalavimus, keliamus notarų biurams ir notarų darbo laikui, nustato Lietuvos Respublikos teisingumo ministras, atsižvelgdamas į tai, kad notaro biuro patalpose turi būti sudarytos tinkamos sąlygos aptarnauti asmenis ir užtikrinti notarinių veiksmų paslapties išsaugojimą.
¶4 Notarų rūmai visuomenės informavimo tikslais savo interneto svetainėje skelbia Lietuvos notarų sąrašą. Šiame sąraše nurodomi notarų biurų pavadinimai, notarų vardai ir pavardės, notarų biurų adresai, telefono ryšio ir (jeigu yra) fakso numeriai, elektroninio pašto adresai, notarų veiklos teritorijos turto paveldėjimo atvejams, jeigu notaro įgaliojimai sustabdyti, įgaliojimų sustabdymo pagrindai. Šie duomenys skelbiami tol, kol pasibaigia notaro įgaliojimai.

### bac85a0b6923
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Notarų biurai“, kuri paskutinį teisės aktą registre priėmė 2013-09-27
Register: „Notarų biurai“ adopted 184 acts, the first 2008-06-11, the last 2013-09-27.

---

## Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros statyba, priežiūra ir naudojimas
1. Geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros ir jos objektų statyba savivaldybės teritorijoje vykdoma laikantis šio įstat […]
2. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros objektų statyba, jeigu objektų statytojas (užsakovas) nėra viešasis vandens tiekėjas, regioninis viešasis […]
3. Paviršinių nuotekų tvarkymo infrastruktūros objektų statyba, jeigu objektų statytojas (užsakovas) yra ne paviršinių nuotekų tvarkytojas ar ne savivaldybės institucija, […]
4. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo infrastruktūra, skirta viešajam geriamojo vandens tiekimui ir nuotekų tvarkymui, nuosavybės teise turi priklausyti […]
5. Paviršinių nuotekų tvarkymo infrastruktūra nuosavybės teise turi priklausyti paviršinių nuotekų tvarkytojui.
6. Kai geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra nuosavybės teise priklauso ne viešajam vandens tiekėjui arba regio […]
1) iki 2027 m. gruodžio 31 d. perimta arba išperkama viešojo vandens tiekėjo, regioninio viešojo vandens tiekėjo ar paviršinių nuotekų tvarkytojo vadovaujantis Geriamojo  […]
2) jeigu dėl geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros ar paviršinių nuotekų tvarkymo infrastruktūros išpirkimo arba perdavimo viešojo vandens tiekėjo […]
7. Asmenys, kurie nėra geriamojo vandens tiekėjai, tačiau jiems nuosavybės teise priklausanti geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo infrastruktūra neperduo […]
8. Jeigu juridiniam asmeniui neišduodama licencija arba geriamojo vandens tiekėjo ir nuotekų tvarkytojo licencijos galiojimas panaikinamas ir dėl to abonentai ir (ar) var […]
9. Viešasis vandens tiekėjas, regioninis viešasis vandens tiekėjas ir (arba) paviršinių nuotekų tvarkytojas, vadovaudamiesi šio straipsnio 11 dalyje nurodytais tinkamumo  […]
10. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros savininkas (ar jo įgaliotas atstovas) savo iniciatyva turi teisę tei […]
11. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros tinkamumo kriterijai:
1) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra ir teisė į ją yra registruoti Lietuvos Respublikos nekilnojamojo turto […]
2) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros techninė būklė atitinka Statybos įstatyme ir jo įgyvendinamuosiuose t […]
3) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra prijungta prie savivaldybei ar viešajam vandens tiekėjui arba regionin […]
12. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros reikalingumo kriterijai:
1) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra yra aglomeracijoje arba savivaldybės viešojoje geriamojo vandens tieki […]
2) viešasis vandens tiekėjas, regioninis viešasis vandens tiekėjas arba paviršinių nuotekų tvarkytojas įvertina geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, pavi […]
>>> 13. Išperkamų geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros objektų vertę, išskyrus Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros objektų perėmimo arba išpirkimo tvarkos apraše numatytus atvejus, nustato nepriklausomi turto arba verslo vertintojai (toliau – turto vertintojai) Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka.
14. Turto vertintoją Viešųjų pirkimų įstatyme nustatyta tvarka parenka ir sutartį su turto vertintoju dėl geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių […]
15. Jeigu dėl šio straipsnio 6 dalyje nurodytų geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros perdavimo ir (arba) jos naudojim […]
16. Kai dėl šio straipsnio 6 dalyje nurodytų geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros išpirkimo, perdavimo ir (ar […]
17. Prašymą nustatyti geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros naudojimo sąlygas ir tvarką teismui teikia viešasi […]
18. Teismas, priėmęs sprendimą nustatyti geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros naudojimo sąlygas ir tvarką, ka […]
19. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūra, vandentiekio įvadai ir (arba) nuotekų išvadai įrengiami viešojo geriamojo vandens tiekimo teritorijoje ( […]
20. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūra naudojama, geriamojo vandens naudojimo įrenginiai, geriamajam vandeniui tiekti reikalingos komunikacijos  […]
21. Geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros objekto savininkas yra atsakingas už geriamojo vandens tiekimo ir nuotekų t […]
22. Bešeimininkės infrastruktūros, naudojamos viešosioms geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo paslaugoms teikti, eksploatavimo ir remonto sąnaudas apmoka  […]
23. Asmenims, kurie savo geriamojo vandens naudojimo įrenginius, geriamajam vandeniui tiekti reikalingas komunikacijas ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvar […]
24. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūra prižiūrima, geriamojo vandens apskaitos prietaisai ir (arba) nuotekų apskaitos prietaisai įrengiami, priž […]
25. Jeigu geriamojo vandens tiekėjo įgaliotas atstovas, norėdamas atlikti geriamojo vandens apskaitos prietaisų ir (arba) nuotekų apskaitos prietaisų, geriamojo vandens t […]
26. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros priežiūros metu nustačius, kad geriamojo vandens apskaitos prietaisas ir (ar) nuotekų apskaitos prietais […]
27. Draudžiama nutraukti geriamojo vandens tiekimą ir (arba) nuotekų tvarkymą daugiabučiams namams dėl atskirų namo butų savininkų (nuomininkų) skolų už suvartotą geriamą […]
28. Prioritetinių patalpų valdytojai (savininkai) ar jų paskirti prižiūrėtojai yra atsakingi už šių patalpų vidaus vandentiekio sistemų rizikos vertinimą.

### 58ff64eebbb0
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos nacionalinio plėtros banko įstatymas
Citing article, whole:
13 straipsnis. Finansavimo šaltiniai ir laikinai laisvų lėšų naudojimas
1. Šio įstatymo 6 straipsnyje nurodytų NPB funkcijų įgyvendinimas gali būti finansuojamas iš valstybės ir savivaldybių biudžetų, Europos Sąjungos, tarptautinių finansų institucijų ir (ar) kitų lėšų.
>>> 2. NPB, atsižvelgdamas į šio ir kitų įstatymų reikalavimus, turi teisę šiame įstatyme nurodytiems NPB tikslams pasiekti, uždaviniams įgyvendinti ir funkcijoms atlikti naudoti nuosavas, pasiskolintas, įgyvendinamų skatinamųjų finansinių priemonių ir valdomų fondų fondų lėšas.
>>> 3. NPB įgyvendinamų skatinamųjų finansinių priemonių ir (ar) valdomų fondų fondų laikinai laisvos lėšos finansų ministro nustatyta tvarka investuojamos ir (ar) Vyriausybės nustatyta tvarka naudojamos kitoms NPB įgyvendinamoms skatinamosioms finansinėms priemonėms įgyvendinti ir (ar) fondų fondams valdyti, užtikrinant lėšų grąžinimą į atitinkamą skatinamosios finansinės priemonės ir (ar) fondų fondo sąskaitą.
>>> 4. NPB įgyvendinamų skatinamųjų finansinių priemonių ir (ar) valdomų fondų fondų lėšos Vyriausybės sprendimu Vyriausybės nustatyta tvarka gali būti skiriamos NPB įstatiniam kapitalui didinti, jeigu tai neprieštarauja Lietuvos Respublikos ir Europos Sąjungos teisės aktams.

### xf01baac3e4b
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### x18f4cd08b01
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### xfd3c6a00805
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### x6434dbd6727
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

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

---

## Lietuvos Respublikos įstatymas dėl Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, statuso
Citing article, whole:
7 straipsnis. Dalyvių organizacijos
>>> 1. Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, organizacija Pasaulinės karo veteranų federacijos tikroji narė yra visuomeninė organizacija, turinti juridinio asmens teises, veikianti pagal Visuomeninių organizacijų įstatymą.
2. Dalyviai gali jungtis į kitas visuomenines organizacijas.

### 5ce70ae38581
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.

---

## Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
14 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2017–2019 metų programoje 2017 met […]
3) paskirstyti savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas 2016 metais savivaldybių negautoms pajamoms padengti;
4) paskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudž […]
5) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms valstybės biudžete numatytus Europos S […]
6) perskirstyti Europos Sąjungos struktūrinių fondų lėšomis finansuotų finansų inžinerijos priemonių arba finansinių instrumentų grįžusias lėšas, grąžintas asignavimų val […]
7) Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 4 priede, tarp teismų, atsižvelgiant į t […]
8) paskirstyti asignavimų valdytojams Finansų ministerijos šio straipsnio 3 dalies 1 punkte nustatytiems tikslams pasiskolintas lėšas;
9) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos (toliau – Krašto apsaugos ministerija) asignavimus turtui įsigyti, išskyrus asignavimus investicijų proj […]
10) paskirstyti asignavimų valdytojams ir savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas Lietuvos Respublikos valstybės ir savivaldybių įstaigų darbuoto […]
11) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių pag […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 5 ir 6 prieduose, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp  […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 11 ir 21 straipsnių nuostatos: su valstybės skola susijusioms išlaidoms apmokė […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
4) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
5) pervesti Vilniaus miesto savivaldybei Finansų ministerijos asignavimuose numatytus 18 600 tūkst. eurų vykdant Vilniaus apygardos administracinio teismo 2016 m. rugsėjo […]
4. Švietimo ir mokslo ministerijai suteikiama teisė:
1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2017 metais priimamų studijuoti pagal pirmosios  […]
2) Vyriausybės nustatyta tvarka perskirstyti specialią tikslinę dotaciją mokinio (klasės, grupės) krepšeliui finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Š […]
3) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministe […]
4) paskirstyti neformaliajam vaikų švietimui skirtas lėšas savivaldybėms, kurias savivaldybės perskirsto neformaliojo vaikų švietimo teikėjams, išskyrus atvejus, kai nefo […]
5) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministe […]
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui įsigyti ir investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipa […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, taip pat perskirstyti asignavimus investicijų projektams ir juos naudoti turtui įsigyti […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2016 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2016 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
6. Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) suteikiama teisė įgalioti Lietuvos Respublikos aplinkos ministerijos Aplinkos projektų valdy […]
7. Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 prioritetą „Informac […]
3) skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 50 000 tūkst. eurų programai „Valstybinės reikšmės žvyrkelių asfaltavimo kelių atkarpoms, jungiančioms […]
8. Lietuvos Respublikos kultūros ministerijai (toliau – Kultūros ministerija), Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai (toli […]
>>> 9. Lietuvos Respublikos ūkio ministerijai (toliau – Ūkio ministerija) suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsnio 1 dalies 6 punktu, iš Ūkio ministerijos asignavimuose tam tikslui numatytų lėšų.
10. Užsienio reikalų ministerijai, suderinus su Finansų ministerija, suteikiama teisė naudoti paliekamus vieno mėnesio išlaidų dydžio pereinamuosius 2016 metų lėšų likuči […]
11. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudže […]

### 9ce35190bf87
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.

---

## Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas
Citing article, whole:
48 straipsnis. Nutarimo vykdymas
1. Valstybinės vartotojų teisių apsaugos tarnybos nutarimas yra vykdomasis dokumentas.
2. Valstybinės vartotojų teisių apsaugos tarnybos nutarimas dėl baudos skyrimo vykdomas Lietuvos Respublikos mokesčių administravimo įstatyme ir Civilinio proceso kodekse nustatyta tvarka.
3. Valstybinės vartotojų teisių apsaugos tarnybos nutarimas įpareigoti pardavėją, paslaugų teikėją, pažeidusius vartotojų teises, nutraukti neteisėtus veiksmus priverstinai vykdomas Civilinio proceso kodekse nustatyta tvarka, jeigu nutarime nurodytas asmuo neįvykdo šio nutarimo savanoriškai per 14 kalendorinių dienų nuo nutarimo įteikimo jam dienos, išskyrus atvejus, kai nutarime nustatytas ilgesnis jo įvykdymo terminas.
4. Valstybinės vartotojų teisių apsaugos tarnybos nutarimas įpareigoti pardavėją, paslaugų teikėją, pažeidusius vartotojų teises, nutraukti neteisėtus veiksmus gali būti pateikiamas vykdyti antstoliui ne vėliau kaip per 180 kalendorinių dienų nuo nutarimo priėmimo arba, nutarimą apskundus teismui, nuo teismo sprendimo įsiteisėjimo dienos, jeigu nutarimas nebuvo panaikintas.

### 056d22354c2d
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 48

---

## Lietuvos Respublikos teisėkūros pagrindų įstatymas
Citing article, whole:
28 straipsnis. Pasiūlymai Vyriausybei ir kitoms valstybės ir savivaldybių institucijoms ir įstaigoms
>>> 1. Vyriausybė iki 2012 m. rugsėjo 1 d. pateikia Seimui įstatymų, kuriuos būtina pakeisti priėmus Teisėkūros pagrindų įstatymą, projektus.
2. Vyriausybė ir kitos šiame įstatyme nurodytos valstybės ir savivaldybių institucijos ir įstaigos iki šio įstatymo įsigaliojimo priima šio įstatymo įgyvendinamuosius teisės aktus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo 25 ir 26 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo 19, 20 straipsnių pakeitimo ir papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 26 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 6 ir 19 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 10 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 2, 3, 5, 6, 7, 8, 10 straipsnių ir ketvirtojo skirsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 15 straipsnio pakeitimo ir Įstatymo papildymo 16-1 straipsniu įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 20 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 15, 16 straipsnių pakeitimo ir 16-1 straipsnio pripažinimo netekusiu galios įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 6 straipsnio pakeitimo ir Įstatymo papildymo 16-2 straipsniu įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 papildymo 5-1, 5-2 ir 5-3 straipsniais įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 20 straipsnio pakeitimo ir Įstatymo papildymo ketvirtuoju-1 skirsniu įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 18 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT67-N6/2021, 2021-05-13, paskelbta TAR 2022-07-01, i. k. 2022-14281
Dėl Lietuvos Respublikos įstatymų nuostatų, susijusių su mokesčių teisinio reguliavimo pakeitimais, atitikties Lietuvos Respublikos Konstitucijai
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 20 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 15 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 6 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 1, 5-3, 6, 10 ir 13 straipsnių pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 5, 6 ir 19 straipsnių pakeitimo įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos teisėkūros pagrindų įstatymo Nr. XI-2220 2, 5, 6, 14, 15, 17, 18, 19, 20, 21, 22, 24-3, 24-4, 24-5, 24-6 ir 26 straipsnių pakeitimo įstatymas

### xf88faa85f2d
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2012-09-01 ankstesnis už priėmimo datą 2012-09-18 | limit: 2012-09-01, adopted: 2012-09-18

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, whole:
20 straipsnis. Su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo reorganizavimas ir likvidavimas
1. Su turtu susietų žetonų emitentas ar kriptoturto paslaugų teikėjas gali būti reorganizuojamas ar likviduojamas jo visuotinio akcininkų susirinkimo sprendimu tik gavus išankstinį priežiūros institucijos leidimą reorganizuoti arba likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją. Sprendimas dėl leidimo reorganizuoti arba likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją priimamas per 3 mėnesius nuo prašymo išduoti šį leidimą pateikimo priežiūros institucijai dienos, mutatis mutandis vadovaujantis Lietuvos banko įstatymo 43^1 straipsnio 1, 2 ir 4 dalių nuostatomis.
2. Teismas priima sprendimą dėl su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo likvidavimo, jeigu per nustatytus terminus neatliekami šio įstatymo 3 straipsnio 7 dalyje nurodyti veiksmai. Kreiptis į teismą dėl su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo likvidavimo turi teisę priežiūros institucija ir su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovas.
3. Jeigu sprendimą reorganizuoti ar likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją priima teismas, prieš priimdamas tokį sprendimą jis privalo gauti priežiūros institucijos išvadą dėl tokio sprendimo įtakos su turtu susietų žetonų emitento ir žetonų turėtojo ar kriptoturto paslaugų teikėjo, jo kliento turtiniams interesams ir visos su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo rinkos sistemos stabilumui ir patikimumui. Priežiūros institucija šią išvadą pateikia per 10 darbo dienų nuo prašymo pateikti išvadą gavimo dienos. Teismas, priėmęs sprendimą reorganizuoti ar likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją, apie tai per 5 darbo dienas nuo sprendimo priėmimo dienos informuoja priežiūros instituciją.
4. Leidimas reorganizuoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją neišduodamas, jeigu:
1) pateikti dokumentai neatitinka Dokumentų ir archyvų įstatyme ir jo įgyvendinamuosiuose teisės aktuose jiems nustatytų reikalavimų, priežiūros institucijos teisės aktuose nustatytų reikalavimų, pateikti ne visi privalomi pateikti dokumentai ar papildomai pareikalauti dokumentai arba jie neatitinka tikrovės;
>>> 2) reorganizavus su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją, jo teisės ir pareigos, susijusios su su turtu susietų žetonų leidimu ar su kriptoturto paslaugų teikimu, pereis juridiniam asmeniui, kuris neturi teisės leisti su turtu susietų žetonų ar teikti kriptoturto paslaugų Lietuvos Respublikoje;
3) galima daryti išvadą, kad bus pažeidžiami su turtu susietų žetonų emitento žetonų turėtojo ar kriptoturto paslaugų teikėjo kliento turtiniai interesai arba gali kilti pavojus visos kriptoturto rinkos sistemos stabilumui ir patikimumui.
5. Jeigu reorganizuojant su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją įsteigiamas naujas su turtu susietų žetonų emitentas ar kriptoturto paslaugų teikėjas, jis šio įstatymo nustatyta tvarka turi gauti su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo licenciją.
6. Leidimas likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją neišduodamas, jeigu:
1) pateikti dokumentai neatitinka Dokumentų ir archyvų įstatyme ir jo įgyvendinamuosiuose teisės aktuose jiems nustatytų reikalavimų, priežiūros institucijos teisės aktuose nustatytų reikalavimų, pateikti ne visi privalomi pateikti dokumentai ar papildomai pareikalauti dokumentai arba jie neatitinka tikrovės;
2) galima daryti išvadą, kad bus pažeidžiami su turtu susietų žetonų emitento žetonų turėtojo ar kriptoturto paslaugų teikėjo kliento turtiniai interesai arba gali kilti pavojus visos kriptoturto rinkos sistemos stabilumui ir patikimumui.
7. Šio straipsnio 1 ir 6 dalys netaikomos, jeigu sprendimas likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją priimamas pagal šio įstatymo 3 straipsnio 7 dalį.

### x81aaf92d01a
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: su

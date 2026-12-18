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

## Lietuvos Respublikos žalos, atsiradusios dėl valdžios institucijų neteisėtų veiksmų, atlyginimo ir atstovavimo valstybei ir Lietuvos Respublikos Vyriausybei įst
Citing article, whole:
4 straipsnis. Ne teismo tvarka atlyginamos žalos dydžio nustatymas
1. Asmeniui, kuriam žala atsirado dėl neteisėto nuteisimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo, neteisėto procesinių prievartos priemonių pritaikymo, neteisėto administracinės nuobaudos – arešto paskyrimo (Lietuvos Respublikos civilinio kodekso 6.272 straipsnio 1 dalis), taip pat asmeniui, dėl kurio tarptautinė institucija yra priėmusi sprendimą dėl žalos atlyginimo (kompensacijos išmokėjimo), tačiau nėra nustačiusi piniginės kompensacijos dydžio, ne teismo tvarka atlyginama reali turtinė žala, t. y. turto netekimas arba sužalojimas, turėtos išlaidos, negautos pajamos (negautas darbo užmokestis ar kitos darbinės pajamos, atskaičius mokesčius ir privalomojo valstybinio socialinio draudimo bei privalomojo sveikatos draudimo įmokas; pašalpos; pensijos), kurias asmuo būtų gavęs, jeigu nebūtų buvę neteisėtų veiksmų, taip pat neturtinė žala, apskaičiuota šio straipsnio nustatyta tvarka. Ne teismo tvarka atlyginamos turtinės žalos dydis negali viršyti 10 000 eurų, o neturtinės žalos dydis negali viršyti 5 000 eurų. Teisingumo ministerija, atlygindama žalą dėl negauto darbo užmokesčio, sumoka pagal Lietuvos Respublikos valstybinio socialinio draudimo įstatymą ir Lietuvos Respublikos gyventojų pajamų mokesčio įstatymą darbdavio ir darbuotojo mokėtinas įmokas ir mokesčius už laikotarpį, per kurį asmuo negavo darbo užmokesčio dėl neteisėtų veiksmų. Privalomojo valstybinio socialinio draudimo įmokos ir gyventojų pajamų mokestis neįskaičiuojami į asmeniui atlyginamos turtinės žalos sumą.
2. Asmeniui, dirbusiam pagal darbo sutartį, žalos dydis už neteisėto kalinimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto laiką apskaičiuojamas pagal vidutinį darbo užmokestį, kuris apskaičiuojamas Lietuvos Respublikos Vyriausybės nustatyta tvarka.
3. Asmeniui, kuris vertėsi individualiu verslu arba profesine veikla, atlyginama už kiekvieną neteisėto kalinimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto dieną. Žalos dydis apskaičiuojamas pagal 12 paskutinių mėnesių iki verslo ar profesinės veiklos nutraukimo dėl neteisėto kalinimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto vidutines apmokestintas pajamas: šios pajamos padalijamos iš tų 12 mėnesių kalendorinių dienų skaičiaus ir padauginamos iš kalendorinių dienų, kurias asmuo buvo neteisėtai kalintas, neteisėtai suimtas, neteisėtai sulaikytas ar atliko neteisėtai paskirtą administracinę nuobaudą – areštą, skaičiaus. Jei asmuo individualiu verslu arba profesine veikla vertėsi trumpiau negu 12 mėnesių, žalos dydis apskaičiuojamas ta pačia tvarka už visą verslo ar profesinės veiklos laikotarpį.
4. Individualios (personalinės) įmonės savininkui, kurio įmonės veikla nutrūko dėl neteisėto kalinimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto, žalos dydis apskaičiuojamas pagal paskutinių praėjusių finansinių metų jo įmonės ataskaitinius rodiklius: įmonės apmokestintos pajamos (pajamos, likusios atskaičius mokesčius) padalijamos iš tų finansinių metų kalendorinių dienų skaičiaus ir padauginamos iš kalendorinių dienų, kurias asmuo buvo neteisėtai kalintas, neteisėtai suimtas, neteisėtai sulaikytas ar atliko neteisėtai paskirtą administracinę nuobaudą – areštą, skaičiaus. Jei individuali (personalinė) įmonė vykdė veiklą ne visus finansinius metus, žalos dydis apskaičiuojamas ta pačia tvarka už visą įmonės veiklos laikotarpį.
5. Asmeniui, kuris mokosi (moksleiviui, studentui ir pan.), ir asmeniui, kuris nedirbo pagal darbo sutartį, nesivertė individualiu verslu ar profesine veikla, bet užsiregistravo valstybinėje darbo biržoje, atlyginama už kiekvieną neteisėto kalinimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto dieną. Žalos dydis apskaičiuojamas pagal Lietuvos Respublikos Vyriausybės nustatytą minimalią mėnesinę algą: ši alga padalijama iš 30 ir padauginama iš kalendorinių dienų, kurias asmuo buvo neteisėtai kalintas, neteisėtai suimtas, neteisėtai sulaikytas ar atliko neteisėtai paskirtą administracinę nuobaudą – areštą, skaičiaus.
6. Valstybės tarnautojams, valstybės politikams, teisėjams ir valstybės pareigūnams žalos dydis už neteisėto kalinimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto laiką apskaičiuojamas pagal vidutinį darbo užmokestį, kuris apskaičiuojamas Lietuvos Respublikos Vyriausybės nustatyta tvarka.
>>> 7. Jeigu konfiskuoto turto neįmanoma grąžinti natūra, žala dėl turto konfiskavimo apskaičiuojama pagal teismo nuosprendžio priėmimo dieną buvusią konfiskuoto turto rinkos vertę, apskaičiuotą Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka.
8. Asmeniui, kuriam buvo paskirti pataisos darbai, atlyginama žala, atsiradusi dėl jo darbo užmokesčio dalies atskaitymo į valstybės pajamas.
9. Žala, atsiradusi dėl baudos paskyrimo, atlyginama atsižvelgiant į asmens pinigais į valstybės pajamas sumokėtą sumą ir į iš asmens pajamų bei turto, iš kurio buvo bauda išieškota, į valstybės pajamas išieškotas sumas.
10. Išlaidų advokato teisinei pagalbai baudžiamojoje ar administracinio teisės pažeidimo byloje apmokėti, išskyrus atvejus, kai baudžiamojoje byloje gynėjo dalyvavimas buvo būtinas ir kai teikiama valstybės garantuojama teisinė pagalba, dydis nustatomas pagal teisinės pagalbos sutartį, tačiau ši suma negali viršyti teisingumo ministro kartu su Lietuvos advokatų tarybos pirmininku patvirtintose rekomendacijose dėl užmokesčio už advokato teikiamą teisinę pagalbą nustatyto dydžio.
11. Atlygintinos neturtinės žalos dydis nustatomas atsižvelgiant į kaltinimo sunkumą, paskirtos bausmės arba nuobaudos dydį, neteisėto laisvės atėmimo, neteisėto kardomojo kalinimo (suėmimo), neteisėto sulaikymo ar neteisėtos administracinės nuobaudos – arešto laiką, informacijos apie neteisėtą nuteisimą, neteisėtą kardomąjį kalinimą (suėmimą), neteisėtą sulaikymą, neteisėtą procesinių prievartos priemonių pritaikymą ar neteisėtą administracinės nuobaudos – arešto paskyrimą viešą paskelbimą ir kitas neturtinės žalos pasekmes, taip pat kitokias aplinkybes.

### 25e968240989
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
59^1 straipsnis. Nuostatų atitikties proporcingumo principui stebėsena (monitoringas)
>>> ¶1 Profesinių kvalifikacijų pripažinimo koordinatorius ir Lietuvos Respublikos kompetentingos institucijos, atsižvelgdamos į pokyčius, įvykusius po atitinkamų nuostatų priėmimo, ir į tai, kaip jos taikomos praktikoje, stebi šių nuostatų atitiktį proporcingumo principui, kaip jis apibrėžtas Teisėkūros pagrindų įstatyme. Nuostatų atitikties proporcingumo principui stebėsena atliekama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka.

### b280b35653c3
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „šių nuostatų atitiktį proporcingumo principui“ apibrėžiama pagal  teisėkūros pagrindų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos valstybės iždo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato Lietuvos Respublikos valstybės iždo turinį, valstybės ižde esančių sąskaitų tvarkymo, šiose sąskaitose esančių lėšų naudojimo, įmokų į sąskaitas, atidarytas valstybės ižde, mokėjimo ir išmokų iš jų atlikimo tvarką, valstybės iždo paskirtį, valdymą, funkcijas ir jų įgyvendinimą, valstybės pinigų fondų steigimą, Rezervinio (stabilizavimo) fondo paskirtį, valstybės piniginių išteklių laikino naudojimo tvarką.
>>> 2. Šiuo įstatymu privalo vadovautis biudžetinės įstaigos, išskyrus biudžetines įstaigas, kurių savininkė yra savivaldybė, viešosios įstaigos, kurių savininkė arba dalininkė, turinti daugiau kaip pusę balsų visuotiniame dalininkų susirinkime, yra valstybė, valstybės įsteigtos ir valstybės valdomos finansų įstaigos, kuriose valstybė turi įstatinio kapitalo ir (ar) balsavimo teisių dalį, suteikiančią teisę kontroliuoti finansų įstaigos veiklą, kiek tai susiję su skatinamųjų finansinių priemonių ir fondų fondų lėšų valdymu, ir subjektai, kaupiantys ir (ar) naudojantys valstybės pinigų fondų lėšas (toliau kartu – įstaigos).
3. Šio įstatymo nuostatos taikomos Valstybinio socialinio draudimo fondo, Socialinio draudimo rezervinio fondo, Privalomojo sveikatos draudimo fondo ir jo rezervo, Garantinio, Ilgalaikio darbo išmokų, Pensijų anuitetų fondų lėšoms, kurios laikomos valstybės ižde atidarytose įstaigų tvarkomose sąskaitose ir (ar), kaip nustatyta šio įstatymo 3 straipsnio 4 dalyje, finansų įstaigose.
4. Šio įstatymo nuostatos netaikomos savivaldybėms, iš savivaldybių biudžetų išlaikomoms biudžetinėms įstaigoms ir savivaldybių įsteigtiems pinigų fondams, viešosioms įstaigoms, kurių savininkė arba dalininkė, turinti daugiau kaip pusę balsų visuotiniame dalininkų susirinkime, yra savivaldybė, taip pat valstybinėms aukštosioms mokykloms, tačiau šie subjektai prireikus turi teisę Lietuvos Respublikos finansų ministro nustatyta tvarka atsidaryti valstybės ižde sąskaitas, kurioms būtų taikomos šio įstatymo nuostatos, susijusios su įstaigų tvarkomomis sąskaitomis.

### x3e5f0b7eddc
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

---

## Lietuvos Respublikos Klaipėdos valstybinio jūrų uosto įstatymas
Citing article, whole:
15 straipsnis. Bendrieji uosto žemės nuomos reikalavimai
>>> 1. Uosto valdytojas uosto žemės sklypą ar jo dalį gali išnuomoti tik viešosios procedūros tvarka, išskyrus atvejus, kai uosto žemė išnuomojama uosto žemėje veiklą vykdančioms pirmos ir antros kategorijos nacionaliniam saugumui užtikrinti svarbioms įmonėms, nuosavybės teise valdančioms statinius uosto žemėje ar patikėjimo teise valdančioms valstybės ar savivaldybės joms perduotus statinius uosto žemėje, tokių statinių tiesioginei paskirčiai, ar įmonėms, valdančioms uosto žemėje esančius nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą, tokių įrenginių ir turto tiesioginei paskirčiai, kaip tai apibrėžiama Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatyme, taip pat jeigu vadovaujantis Koncesijų įstatymu uosto žemė išnuomojama koncesininkui, kai ji reikalinga koncesijos sutarties galiojimo laikotarpiu koncesijos sutarčiai įgyvendinti ir tai numatyta koncesijos dokumentuose.
2. Uosto žemės nuomos mokestis nustatomas atsižvelgiant į išnuomojamo žemės sklypo plotą ir suteiktos naudotis infrastruktūros parametrus.
3. Uosto žemės nuomos sutartis sudaroma raštu ne ilgesniam kaip 50 metų arba koncesijos sutarties galiojimo laikotarpiui, jeigu jis yra trumpesnis negu 50 metų, laikantis Lietuvos Respublikos civilinio kodekso, šio įstatymo, o sudarius koncesijos sutartį – ir Koncesijų įstatymo reikalavimų. Pasibaigus uosto žemės nuomos sutarties terminui, taip pat pasibaigus koncesijos sutarčiai, jeigu, vadovaujantis Koncesijų įstatymu, uosto žemė buvo išnuomota koncesininkui, kai ji buvo reikalinga koncesijos sutarties galiojimo laikotarpiu koncesijos sutarčiai įgyvendinti, ir tai buvo numatyta koncesijos dokumentuose, Civilinio kodekso 6.566 straipsnyje nustatyta pirmumo teisė sudaryti naują uosto žemės nuomos sutartį buvusiam uosto žemės naudotojui nesuteikiama.
4. Uosto žemės nuomos sutartis turi būti įregistruota Nekilnojamojo turto registro informacinėje sistemoje per 3 mėnesius nuo šios sutarties sudarymo dienos. Ši sutartis registruojama uosto žemės naudotojo lėšomis.
5. Uosto žemės nuomos mokesčio apskaičiavimo tvarkos aprašas, kuriame nustatomi ir uosto žemės nuomos mokesčio dydžiai, tvirtinamas ne trumpesniam kaip 5 metų terminui.
6. Uosto žemę subnuomoti draudžiama, išskyrus atvejus, kai ji subnuomojama uosto žemės naudotojo kontroliuojamai įmonei, taip pat kai vadovaujantis Koncesijų įstatymu tai numatyta koncesijų sutartyse ir reikalinga jose numatytai veiklai vykdyti. Kiekvienu subnuomos atveju privaloma suderinti subnuomą su uosto valdytoju, užtikrinti, kad subnuomininko veikla atitiktų uosto funkcinę paskirtį ir kad subnuomininkas atitiktų nacionalinio saugumo interesus. Subnuomininkas įgyja teisę ir pareigą naudotis uosto žeme tokiomis pačiomis sąlygomis, kokiomis naudojosi uosto žemės naudotojas.
7. Uosto žemė gali būti perduota laikinai neatlygintinai naudotis institucijoms, kurių veikla uoste privaloma, taip pat viešosios geležinkelių infrastruktūros valdytojui uoste esančiai viešajai geležinkelių infrastruktūrai eksploatuoti ir naujai viešajai geležinkelių infrastruktūrai statyti.
8. Uosto žemės naudotojams draudžiama nuomoti ar perleisti pagal panaudos sutartį kitiems juridiniams ar fiziniams asmenims uosto žemėje esantį nekilnojamąjį turtą: pastatus, statinius, infrastruktūrą ar jų dalis, išskyrus atvejus, kai toks perleidimas ar naudojimas atitinka uosto funkcinę paskirtį, kai kiti juridiniai ar fiziniai asmenys atitinka nacionalinio saugumo interesų užtikrinimo reikalavimus ir kai apie tokį perleidimą ar naudojimą yra informuotas uosto valdytojas, taip pat kai vadovaujantis Koncesijų įstatymu tai numatyta koncesijų sutartyse ir reikalinga jose numatytai veiklai vykdyti.

### b0e27a3f1c47
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „įrenginių ir turto tiesioginei paskirčiai“ apibrėžiama pagal  nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos pensijų kaupimo įstatymas
Citing article, whole:
21 straipsnis. Pensijų turto investavimo ypatumai
1. Pensijų turtą gali sudaryti tik tokie perleidžiamieji vertybiniai popieriai ir pinigų rinkos priemonės, kurie nustatyti Papildomo savanoriško pensijų kaupimo įstatyme ir kurie įtraukti į prekybą rinkose, pagal Finansinių priemonių rinkų įstatymą laikomose reguliuojamomis ir veikiančiose valstybėje narėje, ar kurie yra įtraukti į prekybą Ekonominio bendradarbiavimo ir plėtros organizacijos valstybėje narėje esančioje reguliuojamoje rinkoje, veikiančioje pagal nustatytas taisykles, pripažintoje ir visuomenei prieinamoje, jeigu ši rinka yra nurodyta pensijų fondo taisyklėse. Pensijų turtą taip pat gali sudaryti išleidžiami nauji perleidžiamieji vertybiniai popieriai, jeigu emisijos sąlygose yra nustatytas įsipareigojimas įtraukti šiuos perleidžiamuosius vertybinius popierius į prekybą reguliuojamoje rinkoje ne vėliau kaip per vienus metus nuo jų išleidimo (jeigu tokia rinka yra ne valstybėje narėje, ji turi būti nurodyta pensijų fondo taisyklėse). Pensijų turtą gali sudaryti Papildomo savanoriško pensijų kaupimo įstatymo 49^1 straipsnio 1 dalyje nurodytos išvestinės finansinės priemonės, laikantis Papildomo savanoriško pensijų kaupimo įstatymo 47 straipsnyje nustatytų investicinių priemonių portfelio diversifikavimo reikalavimų ir 49^1 straipsnyje nustatytų investavimo į išvestines finansines priemones reikalavimų.
2. Į kitą turtą pensijų turtas investuojamas Papildomo savanoriško pensijų kaupimo įstatymo nustatyta tvarka.
3. Iki 20 procentų pensijų fondo grynųjų aktyvų gali būti investuojama į Papildomo savanoriško pensijų kaupimo įstatymo 49 straipsnio 1 dalyje nurodytų sąlygų neatitinkančių kolektyvinio investavimo subjektų investicinius vienetus ar akcijas, jeigu tokie kolektyvinio investavimo subjektai atitinka šias sąlygas:
1) kolektyvinio investavimo subjektas ir (ar) jo valdytojas yra autorizuotas (licencijuotas, jam suteiktas leidimas veikti ar dėl jo atliktas analogiško pobūdžio veiksmas), o jo priežiūrą, kuri turi būti ne mažiau griežta negu Lietuvos banko vykdoma specialiųjų kolektyvinio investavimo subjektų priežiūra, atlieka atitinkamos šalies priežiūros institucija;
2) priežiūros institucija dvišalio susitarimo pagrindu bendradarbiauja su atitinkama užsienio valstybės priežiūros institucija, jeigu ši valstybė nėra valstybė narė arba Ekonominio bendradarbiavimo ir plėtros organizacijos narė.
4. Į kiekvieną iš šio straipsnio 3 dalyje nustatytas sąlygas atitinkančių kolektyvinio investavimo subjektų gali būti investuota ne daugiau kaip 5 procentai pensijų fondo grynųjų aktyvų.
5. Likus mažiau kaip 10 metų iki planuojamo tikslinės grupės pensijų fondo likvidavimo pagal šio įstatymo 18 straipsnį dienos, nauji sandoriai dėl tikslinės grupės pensijų fondo turto investavimo į Papildomo savanoriško pensijų kaupimo įstatymo 45 straipsnio 1 dalies 9–11 punktuose nustatytus investavimo objektus negali būti sudaromi.
>>> 6. Pensijų fondo turtą investuojant pagal Papildomo savanoriško pensijų kaupimo įstatyme nustatytus reikalavimus ir tvarką, pensijų kaupimo bendrovėms taikomos Papildomo savanoriško pensijų kaupimo įstatymo [[7^1 straipsnyje]] nustatytos profesinės civilinės atsakomybės rizikos valdymo priemonės.

Cited law (Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatymas): there is no heading „7^1 straipsnis“ in the law today.
Straipsnio „7^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 6, 7, 8 (iš viso antraščių: 67).

### e789c9542c9c
Tool says: the cited place does not exist in the other law.
Details: „7^1 straipsnyje“ → Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatymas 7^1
Reference: „7^1 straipsnyje“ at 21 str. 6 d.

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
160 straipsnis. Nemokumo administratoriaus padėjėjai
>>> 1. Administratoriaus padėjėjas pagal Įmonių bankroto įstatymą nuo 2020 m. sausio 1 d. laikomas nemokumo administratoriaus padėjėju.
>>> 2. Į nemokumo administratoriaus padėjėjo darbo patirtį yra įskaitomas laikas, kurį jis buvo administratoriaus padėjėju pagal Įmonių bankroto įstatymą per paskutinius 3 metus iki 2019 m. gruodžio 31 d.
>>> 3. Į nemokumo administratoriaus darbo patirtį, kurios yra reikalaujama įdarbinant nemokumo administratoriaus padėjėją, yra įskaitomas laikas, kurį jis turėjo teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (arba) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą.
4. Nemokumo administratorius, neatitinkantis šiame įstatyme nustatytų reikalavimų, būtinų siekiant įdarbinti nemokumo administratoriaus padėjėją, turi teisę tęsti iki 2019 m. gruodžio 31 d. sudarytas darbo sutartis su administratoriaus padėjėju, bet ne ilgiau kaip 2 metus nuo tokios darbo sutarties sudarymo dienos.

### 5e10107c602b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

### e4daa3959353
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

### 1dfb6167411c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos komercinio arbitražo įstatymas
Citing article, whole:
49 straipsnis. Arbitražinio nagrinėjimo pabaiga
1. Arbitražinis nagrinėjimas baigiamas galutiniu arbitražo teismo sprendimu arba šio straipsnio 2 ir 4 dalyse nustatytais pagrindais priimta arbitražo teismo nutartimi.
2. Arbitražo teismas priima nutartį nutraukti arbitražinį nagrinėjimą, kai:
1) byla negali būti nagrinėjama arbitraže;
2) yra įsiteisėjęs teismo sprendimas, priimtas dėl ginčo tarp tų pačių šalių, dėl to paties dalyko ir tuo pačiu pagrindu;
3) yra įsiteisėjęs arbitražo teismo sprendimas, priimtas dėl ginčo tarp tų pačių šalių, dėl to paties dalyko ir tuo pačiu pagrindu;
4) ieškovas atsisakė ieškinio, nebent atsakovas prieštarauja dėl ieškinio atsisakymo ir arbitražo teismas pripažįsta atsakovo teisinį interesą galutinai išspręsti ginčą;
5) šalys sudarė taikos sutartį arba arbitražo teismas nusprendė pabaigti arbitražo procesą nutartimi šio įstatymo 47 straipsnio 1 dalies 2 punkte nustatyta tvarka;
6) fizinis asmuo, kuris buvo viena iš bylos šalių, mirė, o jo teisių perėmimas negalimas;
7) juridinis asmuo, kuris buvo viena iš bylos šalių, likviduotas, o jo teisių perėmimas negalimas;
8) nebeįmanoma nagrinėti arbitražo bylos ir ieškovas neturi teisės ateityje kreiptis į arbitražą dėl to paties ginčo išsprendimo.
3. Nutraukus arbitražinį nagrinėjimą, šalims neleidžiama pakartotinai kreiptis į arbitražą dėl ginčo tarp tų pačių šalių, dėl to paties dalyko ir tuo pačiu pagrindu.
4. Arbitražo teismas turi teisę priimti nutartį palikti prašymą dėl arbitražo pradžios arba ieškinį nenagrinėtą, kai:
1) prašymą dėl arbitražo pradžios padavė arba ieškinį pareiškė neveiksnus fizinis asmuo;
2) prašymą dėl arbitražo pradžios ieškovo vardu padavė arba ieškinį ieškovo vardu pareiškė neįgaliotas vesti arbitražo bylą asmuo;
3) arbitražo teisme nagrinėjamas ginčas tarp tų pačių šalių, dėl to paties dalyko ir tuo pačiu pagrindu;
4) abi šalys, neprašiusios nagrinėti bylos joms nedalyvaujant, neatvyko be svarbių priežasčių;
5) prašymą dėl arbitražo pradžios padavęs ar ieškinį pareiškęs asmuo nesumokėjo nustatytų arbitražo išlaidų;
6) ieškovas nepareiškia ieškinio pagal šio įstatymo 30 ar 32 straipsnio reikalavimus;
7) šalys, kurioms neiškelta bankroto byla, prašo ginčo nenagrinėti arbitraže remdamosi šio straipsnio 8 dalimi;
8) arbitražo teismas nusprendžia, kad tolesnis arbitražo bylos nagrinėjimas negalimas ar neįmanomas.
5. Prašymą dėl arbitražo pradžios arba ieškinį palikus nenagrinėtą, šalys nepraranda galimybės pakartotinai kreiptis į arbitražą dėl ginčo išsprendimo.
6. Arbitražo teismo nutartis įsiteisėja nuo priėmimo momento ir šalių turi būti vykdoma.
7. Bankroto bylos iškėlimas arbitražinio susitarimo šaliai ar kitos bankroto procedūros arbitražinio susitarimo šaliai taikymas nedaro įtakos arbitražo procesui, arbitražinio susitarimo galiojimui ir taikymui, galimybei ginčą spręsti arbitraže ir arbitražo teismo kompetencijai spręsti ginčą, išskyrus šio straipsnio 8 ir 9 dalyse nurodytas išimtis.
8. Įmonė, kuriai iškelta bankroto byla, negali sudaryti naujo arbitražinio susitarimo. Turtiniai reikalavimai arbitražinio susitarimo šaliai, kuriai iškelta bankroto byla, nagrinėjami bankroto bylą iškėlusiame teisme, kai to prašo visos arbitražinio susitarimo šalys, kurioms bankroto byla neiškelta.
>>> 9. Jeigu turtiniai reikalavimai arbitražinio susitarimo šaliai, kuriai iškelta bankroto byla, nagrinėjami arbitraže, arbitražo teismas turi suteikti protingą laiko tarpą bankroto administratoriui susipažinti su arbitražo byla ir pasirengti jos nagrinėjimui, o ieškovas turi pranešti bankroto bylą nagrinėjančiam teismui apie arbitraže nagrinėjamus reikalavimus ir pateikti juos pagrindžiančius paaiškinimus ir įrodymų aprašą. Arbitražo teismas sprendimu nustato šalių tarpusavio reikalavimų dydį. Priėmus arbitražo teismo sprendimą, bankroto bylą nagrinėjantis teismas patvirtina arbitražo teismo sprendimu nustatytus šalių tarpusavio reikalavimus. Bankroto bylą nagrinėjantis teismas gali netvirtinti arbitraže nagrinėjamų kreditoriaus reikalavimų tol, kol bus priimtas tų reikalavimų dydį patvirtinantis arbitražo teismo sprendimas, tačiau teismas patvirtina visus neginčijamus reikalavimus (neginčijamą jų dalį) Lietuvos Respublikos įmonių bankroto įstatymo nustatyta tvarka.
10. Arbitražo teismo įgaliojimai pasibaigia priėmus galutinį arbitražo teismo sprendimą (išskyrus šio įstatymo 45 straipsnyje ir 50 straipsnio 6 dalyje numatytus atvejus), nutraukus arbitražo bylą ar palikus prašymą dėl arbitražo pradžios arba ieškinį nenagrinėtą.
VIII SKYRIUS
ARBITRAŽO TEISMO SPRENDIMO PANAIKINIMAS

### fbe5c2c1795d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos žemės ūkio paskirties žemės įsigijimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. Valstybinės žemės ūkio paskirties žemės įsigijimas
1. Laisva valstybinė žemės ūkio paskirties žemė neparduodama, išskyrus šio straipsnio 2 dalyje nurodytus atvejus. Šio straipsnio 2 dalies 3, 5 ir 6 punktuose įvardyta val […]
2. Teisę be aukciono pirkti valstybinę žemės ūkio paskirties žemę Vyriausybės nustatyta tvarka turi:
1) asmenys, nuosavybės teise turintys žemės ūkio veiklai naudojamus statinius ir įrenginius, – šiems statiniams ir įrenginiams būtinus eksploatuoti jų naudojamus žemės ūk […]
2) asmeninio ūkio žemės naudotojai – jų naudojamus asmeninio ūkio žemės sklypus;
>>> 3) privačių žemės sklypų savininkai – tarp jų nuosavybės teise valdomų žemės sklypų įsiterpusius valstybinės žemės ūkio paskirties žemės plotus, ne didesnius kaip 3 ha, taip pat tarp jų nuosavybės teise valdomų žemės sklypų ir stabilių kraštovaizdžio objektų (kelių (gatvių), geležinkelių, miškų sklypų (plotų), vandens telkinių) įsiterpusius valstybinės žemės ūkio paskirties žemės plotus, ne didesnius kaip 3 ha, jeigu šiuose plotuose negalima suformuoti atskirų žemės sklypų arba žemės sklypų su privažiuojamaisiais keliais, išskyrus Lietuvos Respublikos saugomų teritorijų įstatymo [[31 straipsnio 7 dalyje]] ir Žemės reformos įstatymo 8 straipsnio 6 dalyje nurodytus valstybinės žemės plotus. Įsiterpusiu valstybinės žemės ūkio paskirties žemės sklypu nelaikomas žemės sklypas, kuris ribojasi su laisvos valstybinės žemės plotu, nesuformuotu kaip atskiras valstybinės žemės sklypas. Pirmumo teisė pirkti įsiterpusį valstybinės žemės ūkio paskirties žemės plotą taikoma jį nuomojančiam besiribojančio žemės sklypo savininkui;
4) žemės sklypo bendraturčiai, jeigu žemės sklypas valstybei priklauso bendrosios dalinės nuosavybės teise su kitais bendraturčiais – privačiais asmenimis, kai nėra galim […]
5) valstybinės žemės ūkio paskirties žemės sklypų naudotojai, kurie šią žemę naudoja žemės ūkio veiklai vykdyti – ne didesnius kaip 3 ha savo teisėtai naudojamus valstybi […]
6) privačių žemės sklypų savininkai – ne didesnius kaip 3 ha laisvus valstybinės žemės ūkio paskirties žemės sklypus, kurie ribojasi su jų nuosavybės teise turimais žemės […]
2^1. Vienam asmeniui šio straipsnio 2 dalies 5 ir 6 punktuose nurodytais pagrindais parduodamų valstybinės žemės ūkio paskirties žemės sklypų bendras plotas negali viršyt […]
3. Žemės ūkio paskirties žemės sklypų formavimo eiliškumas asmenims, išvardytiems šio straipsnio 2 dalyje, nustatomas Žemės reformos įstatyme.
4. Žemės ūkio paskirties žemės sklypo, įsigyto iš valstybės pagal šį įstatymą, pagrindinė žemės naudojimo paskirtis gali būti keičiama ne anksčiau kaip po 5 metų nuo žemė […]
5. Jeigu pagal šį įstatymą įsigytos žemės ūkio paskirties žemės kainai taikytas žemės kainą mažinantis koeficientas, asmenys, įsigiję tokią žemę, teisę perleisti ją kitie […]
6. Šio straipsnio 2 dalies 4, 5 ir 6 punktuose nurodytų be aukciono parduodamų valstybinės žemės ūkio paskirties žemės sklypų pardavimo kaina yra rinkos vertė, nustatyta  […]
7. Valstybės biudžeto pajamos, gautos už parduotus valstybinės žemės ūkio paskirties žemės sklypus, paskirstomos taip:
1) 10 procentų – į Nacionalinės žemės tarnybos sąskaitą valstybinės žemės ūkio paskirties žemės sklypams formuoti apleistuose valstybinės žemės plotuose ar Žemės įstatymo […]
2) 80 procentų – į Valstybės gynybos fondą.

Cited law (Lietuvos Respublikos saugomų teritorijų įstatymas), 31 straipsnis today:
31 straipsnis. Valstybinės saugomų teritorijų kontrolės ir prevencinės veiklos saugomose teritorijose organizavimas
1. Žemės naudojimo ir žemės savininkų, valdytojų ir naudotojų, gamtos išteklių naudotojų ir lankytojų veiklos, reglamentuojamos pagal šio įstatymo 5 straipsnyje nurodytus veiklos saugomose teritorijose reglamentavimo dokumentus (išskyrus apsaugos sutartis, nurodytas šio įstatymo 5 straipsnio 4 punkte), kontrolę saugomose teritorijose pagal kompetenciją vykdo aplinkos apsaugos valstybinės kontrolės pareigūnai, teritorijų planavimo valstybinės priežiūros pareigūnai, statybos valstybinės priežiūros pareigūnai, nekilnojamojo kultūros paveldo apsaugos pareigūnai. Apsaugos sutarčių, nurodytų šio įstatymo 5 straipsnio 4 punkte, priežiūrą atlieka jas sudariusios saugomų teritorijų direkcijos arba Valstybinė saugomų teritorijų tarnyba.
2. Valstybinė saugomų teritorijų kontrolė aplinkos apsaugos ir gamtos išteklių naudojimo srityje organizuojama kaip sudedamoji aplinkos apsaugos valstybinės kontrolės dalis vadovaujantis Aplinkos apsaugos valstybinės kontrolės įstatymo nuostatomis.
3. Valstybinę saugomų teritorijų kontrolę aplinkos apsaugos ir gamtos išteklių naudojimo srityje vykdo Aplinkos apsaugos valstybinės kontrolės įstatyme nurodytos institucijos, nekilnojamųjų kultūros vertybių apsaugos srityje – Nekilnojamojo kultūros paveldo apsaugos įstatyme nurodytos institucijos.
4. Prevencinę veiklą saugomose teritorijose vykdo saugomų teritorijų direkcijos. Prevencinė veikla vykdoma norint išvengti apsaugos ir naudojimo režimo pažeidimų, padidinti informacijos apie veiklos galimybes ir apribojimus saugomoje teritorijoje sklaidą ir prieinamumą įtraukiant vietos gyventojus, bendruomenes, kitus suinteresuotus asmenis į vertybių išsaugojimą, ugdant vietos gyventojų, saugomų teritorijų lankytojų ir kitų asmenų sąmoningumą, vertybių išsaugojimo būtinybės supratimą.
5. Valstybiniuose parkuose, valstybiniuose draustiniuose, biosferos rezervatuose, biosferos poligonuose, valstybinių gamtinių rezervatų buferinės apsaugos zonose ir „Natura 2000“ tinklo teritorijose aplinkos ministras, atsižvelgdamas į būtinybę suvaldyti saugomoms vertybėms keliamas grėsmes, gali drausti arba riboti sausumos motorinių transporto priemonių, plaukiojimo ir plūduriuojančių priemonių naudojimą ir judėjimą (išskyrus draudimą plaukti vidaus vandenų keliu ir išplaukimą į vidaus vandenų kelią nuo nustatyta tvarka įrengtų plaukiojimo priemonių laikymo ar plaukiojimo priemonių nuleidimo į vandenį vietų), nustatyti leidimų plaukioti plaukiojimo priemonėmis, įskaitant už mokestį, išdavimo tvarką, žvejybą, grybų ir augalų, taip pat jų dalių rinkimą, saugomų objektų naudojimą ir lankymą. Valstybinė saugomų teritorijų tarnyba, vadovaudamasi Viešojo administravimo įstatymu, nustatydama mokamų leidimų plaukioti plaukiojimo priemonėmis kainą, atsižvelgia į lankyti skirtos infrastruktūros išlaikymo sąnaudas ir lankytojams teikiamų paslaugų savikainą, išimtiniais atvejais – į būtinybę reguliuoti lankytojų srautą.
AŠTUNTASIS SKIRSNIS
žemės nuosavybė ir ŽEMĖS SAVININKŲ, NAUDOTOJŲ, VALDYTOJŲ TEISĖS IR PAREIGOS SAUGOMOSE TERITORIJOSE

### a07f22c3c231
Tool says: the cited place does not exist in the other law.
Details: „31 straipsnio 7 dalyje“ → Lietuvos Respublikos saugomų teritorijų įstatymas 31 str. 7 d.
Reference: „31 straipsnio 7 dalyje“ at 4 str. 2 d. 3 p.

---

## Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas
Citing article, whole:
33 straipsnis. Interesų konfliktas perkančiajame subjekte
1. Atliekant pirkimus, kylantiems perkančiojo subjekto interesų konfliktams priskiriami atvejai, kai perkantieji subjektai, kurie yra perkančiosios organizacijos ar pagalbinės pirkimų veiklos paslaugų teikėjo darbuotojai, iniciatoriai, Komisijos nariai, ekspertai ar stebėtojai, dalyvaujantys pirkime ar galintys daryti įtaką jo rezultatams, turi tiesioginį ar netiesioginį finansinį, ekonominį ar kitokio pobūdžio asmeninį suinteresuotumą, galintį pakenkti jų nešališkumui ir nepriklausomumui pirkimo metu.
2. Perkantysis subjektas, kuris yra perkančioji organizacija, siekdamas užkirsti kelią pirkimuose kylantiems interesų konfliktams, turi:
1) reikalauti, kad kiekvienas šio straipsnio 1 dalyje nurodytas asmuo pirkime dalyvautų ar su pirkimu susijusius sprendimus priimtų tik prieš tai pasirašęs konfidencialumo pasižadėjimą, Viešųjų ir privačių interesų derinimo įstatymo nustatyta tvarka deklaravęs privačius interesus, o asmenys, kuriems neprivaloma deklaruoti privačius interesus, – Viešųjų pirkimų tarnybos kartu su Vyriausiąja tarnybinės etikos komisija nustatytos formos nešališkumo deklaraciją;
>>> 2) pateikti šio įstatymo 102 straipsnio 2 dalies 1 punkte nurodytoje ataskaitoje Viešųjų ir privačių interesų derinimo įstatymo [[4 straipsnio 3 dalies 8 punkte]] nurodytų asmenų, kurie susiję su pirkimu, už kurį teikiama ataskaita, vardus, pavardes.
TAR pastaba. 2 dalies 2 punktas įsigalioja 2024-01-01.
3. Šio straipsnio 1 dalyje nurodyti asmenys, patekę į interesų konflikto situaciją, privalo nusišalinti ar gali būti nušalinami nuo su atitinkamu pirkimu susijusių sprendimų rengimo, svarstymo, priėmimo proceso ar jo stebėjimo vadovaujantis Viešųjų ir privačių interesų derinimo įstatymu.

Cited law (Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas), 4 straipsnis today:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant privačių interesų deklaraciją (toliau – deklaracija). Už deklaracijoje pateiktų duomenų tikrumą atsako deklaruojantis asmuo.
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba deklaruojantys asmenys, (toliau visi kartu – institucijos ir įstaigos) vadovai ar jų įgalioti asmenys informuoja į pareigas renkamus, priimamus ir skiriamus asmenis ir asmenis, kuriems privaloma deklaruoti privačius interesus kitais pagrindais (deklaruojančio asmens statusą turintis asmuo), apie pareigą pateikti deklaraciją. Deklaruojantis asmuo apie šią pareigą informuojamas priėmimo, skyrimo į pareigas ar deklaruojančio asmens statuso įgijimo metu.
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) biudžetinių įstaigų stebėtojų tarybų nariams;
6) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
7) valstybės ar savivaldybių įmonių valdybų nariams;
8) viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdybų ar kitų kolegialių valdymo organų nariams;
9) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
10) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
11) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
12) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
13) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

OLDER EDITION (2020-07-11) of the cited article:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant priv […]
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba dekl […]
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
6) valstybės ar savivaldybių įmonių valdybų nariams;
7) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
8) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
9) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
10) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
11) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

### 178078fcdec4
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 straipsnio 3 dalies 8 punkte“ veda į  viešųjų ir privačių interesų derinimo įstatymas 4 str. 3 d. 8 p., bet tekstas, kuris ten buvo 2020-07-11 redakcijoje, dabar yra 4 str. 3 d. 10 p.
Reference: „4 straipsnio 3 dalies 8 punkte“ at 33 str. 2 d. 2 p.

---

## Lietuvos Respublikos kelių įstatymas
Citing article, whole:
5 straipsnis. Kelių plėtros politika, strategija ir jų įgyvendinimas
1. Kelių priežiūros ir plėtros valstybės politikos kryptis nustato Seimas priimdamas įstatymus.
2. Susisiekimo ministerija formuoja kelių priežiūros ir plėtros valstybės politiką, organizuoja, koordinuoja ir kontroliuoja jos įgyvendinimą, tvirtina valstybinės reikšmės kelių plėtros, modernizavimo ir veiklos užtikrinimo pažangos priemones, Lietuvos kelių projektavimo normatyvinius dokumentus, nustato prisijungimo prie valstybinės reikšmės kelių tvarką ir sąlygas.
3. Valstybinės reikšmės kelių valdytojas organizuoja ir koordinuoja valstybinės reikšmės kelių atkūrimą, priežiūrą ir plėtrą, taip pat:
1) atlieka valstybinės reikšmės kelių projektavimo, tiesimo, statybos, rekonstravimo, taisymo (remonto) ir priežiūros darbų užsakovo funkcijas;
2) atlieka valstybinės reikšmės kelių būklės ir eismo tyrimus;
3) tvarko ir analizuoja duomenis apie valstybinės reikšmės kelius;
4) teikia Susisiekimo ministerijai pasiūlymus dėl valstybinės reikšmės kelių tinklo plėtros, modernizavimo ir priežiūros užtikrinimo pažangos priemonių rengimo;
5) atlieka planuojamų valstybinės reikšmės kelių tiesimo, statybos ir rekonstrukcijos projektų analizę, Lietuvos Respublikos Vyriausybės nustatytais atvejais ir jos nustatyta tvarka atlieka šių projektų sąnaudų ir naudos analizę ir pasirenka geriausią projekto įgyvendinimo galimybę, ir šio pasirinkimo rezultatus paskelbia savo interneto svetainėje;
6) atlieka valstybinės reikšmės kelių projektavimo, tiesimo, statybos, rekonstravimo, taisymo (remonto) ir priežiūros darbų, kurie finansuojami valstybės biudžeto lėšomis ar iš kitų finansavimo šaltinių, kokybės vertinimą, kokybės kontrolinius patikrinimus ir techninę, ekonominę ir aplinkos apsaugos stebėseną;
7) skaidriomis ir nediskriminacinėmis sąlygomis, vadovaudamasi Elektroninių ryšių įstatymo 45 straipsniu (išskyrus 45 straipsnio 5 dalies nuostatą, kad Lietuvos Respublikos ryšių reguliavimo tarnyba, nagrinėdama tarp infrastruktūros naudotojo ir infrastruktūros valdytojo kilusį ginčą, turi teisę nustatyti užmokesčio už naudojimąsi elektroninių ryšių infrastruktūra ir (arba) tinkamos paskirties fizine infrastruktūra dydį), suteikia operatoriams, siekiantiems užtikrinti ryšį, reikalingą eismo dalyvių įrenginiams, transporto sistemoms ir transporto priemonėms veikti, bendrai naudotis valstybinės reikšmės kelių valdytojo patikėjimo teise valdomais, naudojamais ir disponuojamais ryšių bokštais, esančiais valstybinės reikšmės keliuose, (toliau – ryšių bokštų bendras naudojimas). Sutartyje dėl ryšių bokštų bendro naudojimo turi būti numatytas ne ilgesnis kaip 10 metų sutarties galiojimo terminas, kuris gali būti pratęsiamas tam pačiam laikotarpiui neribotą kartų skaičių, užmokesčio dydis, jo mokėjimo ir peržiūros tvarka, 0,05 procento dydžio delspinigiai nuo laiku operatoriaus nesumokėtos sumos už kiekvieną uždelstą kalendorinę dieną, operatoriaus atsakomybė už netinkamą sutarties įsipareigojimų vykdymą, sutarties nutraukimo atvejai ir tvarka. Užmokestis, kurį moka operatoriai už ryšių bokštų bendrą naudojimą, yra apskaičiuojamas susisiekimo ministro nustatyta tvarka ir turi būti pagrįstas patirtomis ryšių bokštų įrengimo, eksploatavimo sąnaudomis ir protingumo kriterijų atitinkančia investicijų grąža. Lėšos, gautos už ryšių bokštų bendrą naudojimą, yra valstybinės reikšmės kelių valdytojo pajamos. Šios lėšos naudojamos ryšių bokštams statyti ir jiems funkcionuoti reikalingiems elektros, ryšių linijų įvadams įrengti skirtai paskolai grąžinti ir palūkanoms mokėti, taip pat ryšių bokštų ir jiems funkcionuoti reikalingų elektros, ryšių linijų įvadų eksploatavimo sąnaudoms ir kitoms su šio turto eksploatavimu, naudojimu ir priežiūra susijusioms sąnaudoms padengti.
4. Vietinės reikšmės kelių projektavimo, tiesimo, statybos, rekonstravimo, taisymo (remonto) ir priežiūros užsakovo funkcijas vykdo jų savininkai ir (ar) valdytojai.
5. Neteko galios nuo 2020-09-01
6. Kelių projektavimo, tiesimo, statybos, rekonstravimo ir taisymo (remonto) darbai vykdomi Viešųjų pirkimų įstatymo ir kitų teisės aktų nustatyta tvarka. Keliai gali būti tiesiami ar rekonstruojami koncesiniais pagrindais.
7. Gatvių, kurios nėra valstybinės reikšmės kelių tąsa, projektavimo, tiesimo, rekonstravimo, taisymo (remonto) ir priežiūros darbus organizuoja ir užsakovo funkcijas atlieka savivaldybės. Gatvių, kurios yra valstybinės reikšmės kelių tąsa, projektavimo, tiesimo, rekonstravimo, taisymo (remonto) ir priežiūros darbų tvarką nustato Vyriausybė.
>>> 8. Geležinkelių pervažų įrengimą ir priežiūrą reglamentuoja Geležinkelio transporto kodeksas.

### 6d232efccf81
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos geležinkelio transporto kodeksas
Register: the cited law is not in force since 2004-05-01.

---

## Lietuvos Respublikos vadovybės apsaugos įstatymas
Citing article, whole:
47 straipsnis. Tarnybos stažas
1. Pareigūno tarnybos stažas skaičiuojamas tarnybos pradžia laikant jo priėmimo į tarnybą Vadovybės apsaugos tarnyboje datą ir į tarnybos stažą papildomai įskaitant (tarp jų ir laikotarpius, buvusius iki 1990 m. kovo 11 d.):
1) faktinį tarnybos vidaus reikalų, vidaus tarnybos, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Lietuvos Respublikos specialiųjų tyrimų tarnyboje, Kalėjimų departamente prie Lietuvos Respublikos teisingumo ministerijos (toliau – Kalėjimų departamentas), jam pavaldžiose įstaigose ir valstybės įmonėse, Lietuvos Respublikos muitinėje laiką nuo paskyrimo į pareigūno pareigas ar kario statuso įgijimo dienos;
2) darbo įstaigose ir organizacijose laiką, jeigu pareigūnas buvo nusiųstas dirbti į jas būdamas įtrauktas į Vidaus reikalų ministerijos, Lietuvos Respublikos valstybės saugumo departamento ar Lietuvos Respublikos krašto apsaugos ministerijos kadrų rezervą ar Specialiųjų tyrimų tarnybos personalo rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laiką, jeigu vėliau jis išteisintas;
4) faktinį tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laiką – Vyriausybės nustatyta tvarka;
>>> 5) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje prie Lietuvos Respublikos vidaus reikalų ministerijos, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose, Kalėjimų departamente ir jam pavaldžiose įstaigose ir valstybės įmonėse laiką Lietuvos Respublikos darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno pareigoms;
>>> 6) darbo laiką, dirbtą profesionaliosios priešgaisrinės apsaugos padalinio vadovu, operatyviniu budėtoju, profilaktikos instruktoriumi, sargybos viršininku, skyrininku, ugniagesiu (gaisrininku), vairuotoju, dispečeriu, dujų ir dūmų apsaugos tarnybos meistru (priešdūminės ir priešdujinės tarnybos meistru) Darbo sutarties įstatymo pagrindais, jeigu vėliau šis darbuotojas buvo paskirtas statutiniu priešgaisrinės apsaugos pareigūnu;
7) vieną tarnybos ar darbo dieną Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d. ir Lietuvos Respublikos vadovybės apsaugos tarnyboje bei Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. balandžio 11 d. iki 1991 m. rugpjūčio 23 d. – kaip tris tarnybos dienas;
8) pareigūnui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmeniui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
9) mokymosi statutinėse profesinio mokymo įstaigose, aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laiką. Mokymosi tokiose pat kitų valstybių mokyklose laikas gali būti įskaitytas į tarnybos Vadovybės apsaugos tarnyboje stažą Vyriausybės nustatyta tvarka. Į tarnybos Vadovybės apsaugos tarnyboje stažą taip pat įskaitoma pusė mokymosi kitose aukštosiose mokyklose laiko, jeigu jas baigę asmenys per 3 mėnesius raštu pareiškė valią būti priimti į Vadovybės apsaugos tarnybą, pailginant šį 3 mėnesių laikotarpį ligos, nėštumo ir gimdymo bei tėvystės atostogų, taip pat būtinosios tarnybos kariuomenėje ar dalyvavimo kariniuose mokymuose trukme;
10) pareigūno laikinojo nedarbingumo laiką, kasmetinių, papildomų, nėštumo ir gimdymo, tėvystės, vaiko priežiūros, mokymosi, persikėlimo ir nemokamų atostogų laiką, priverstinės pravaikštos dėl neteisėto atleidimo iš pareigų laiką, taip pat buvimo Vidaus reikalų ministerijos personalo žinioje laiką;
11) vieną tarnybos dieną tarptautinių organizacijų misijose Vyriausybės siuntimu taikos įvedimo misijose – kaip 3 dienas, taikos palaikymo misijose ir patarėjų bei stebėtojų misijose – kaip 2 dienas.
2. Priedo už tarnybos Lietuvos valstybei metus dydis yra 1 procentas pareiginės algos už kiekvienus metus, įskaičiuojamus į pagal šio straipsnio 1 dalyje nustatytą tarnybos stažą, į jį papildomai įskaitant Valstybės tarnybos įstatyme nustatytą valstybės tarnautojo tarnybos stažą. Priedas už tarnybos Lietuvos valstybei metus negali viršyti 20 procentų pareiginės algos.

### ef7ef5affc5c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.

### e5596a791cef
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos nesąžiningos prekybos praktikos žemės ūkio ir maisto produktų tiekimo grandinėje draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. Draudžiami nesąžiningos prekybos praktikos veiksmai
1. Draudžiama ši nesąžiningos prekybos praktika, kai pirkėjas su tiekėju atsiskaito:
1) už greitai gendančius žemės ūkio ir maisto produktus – vėliau kaip per 30 kalendorinių dienų;
2) už kitus žemės ūkio ir maisto produktus, nepriskirtinus šios dalies 1 punkte nurodytiems produktams, kurių sąrašą tvirtina Lietuvos Respublikos Vyriausybės įgaliota in […]
a) vėliau kaip per 30 kalendorinių dienų;
b) kai atsiskaitoma dalimis, – 50 procentų sumos vėliau nei per 30 kalendorinių dienų ir likusius 50 procentų sumos vėliau nei per 60 kalendorinių dienų;
3) už kitus žemės ūkio ir maisto produktus, nepriskirtinus šios dalies 1 ir 2 punktuose nurodytiems produktams:
a) vėliau kaip per Atsiskaitymo už žemės ūkio produkciją įstatymo 6 straipsnio 2 ir 3 dalyse nustatytus terminus, kai pirkimo–pardavimo sutartis sudaryta tarp tiekėjo ir  […]
b) vėliau kaip per 60 kalendorinių dienų, kai pirkimo–pardavimo sutartis sudaryta tarp tiekėjo ir pirkėjo, nenurodyto šio punkto a papunktyje.
2. Atsiskaitymo terminai, nurodyti šio straipsnio 1 dalyje, į kuriuos įskaitoma žemės ūkio ir maisto produktų įkainojimo trukmė, skaičiuojami nuo:
1) žemės ūkio ir maisto produktų pristatymo laikotarpio, kuris baigiasi paskutinę kalendorinio mėnesio dieną, pabaigos, kai pirkimo–pardavimo sutartyje numatytas reguliar […]
2) žemės ūkio ir maisto produktų pristatymo dienos, kai pirkimo–pardavimo sutartyje nenumatytas reguliarus tiekimas.
3. Nepaisant šio straipsnio 2 dalies nuostatų, atsiskaitymo terminai, į kuriuos įskaitoma žemės ūkio ir maisto produktų įkainojimo trukmė, skaičiuojami nuo mokėtinos sumo […]
1) mokėtiną sumą nustatė tiekėjas savo aiškiai raštu išreikšta valia;
2) mokėtinos sumos nustatymo diena yra vėlesnė negu žemės ūkio ir maisto produktų pristatymo diena ar pristatymo laikotarpio pabaiga.
4. Draudžiama ši nesąžiningos prekybos praktika, kai:
1) pirkėjas atšaukia greitai gendančių žemės ūkio ir maisto produktų užsakymus likus per mažai laiko, kad būtų galima pagrįstai tikėtis, jog tiekėjas suras alternatyvių t […]
2) pirkėjas vienašališkai pakeičia pirkimo–pardavimo sutarties ir (arba) paslaugų teikimo sutarties sąlygas dėl žemės ūkio ir maisto produktų tiekimo arba pristatymo dažn […]
3) pirkėjas reikalauja, kad tiekėjas atliktų tiesioginius arba netiesioginius mokėjimus, nesusijusius su tiekėjo žemės ūkio ir maisto produktų pardavimu;
4) pirkėjas reikalauja, kad tiekėjas sumokėtų už sugedusius arba prarastus žemės ūkio ir maisto produktus, arba abiem atvejais, kai nuostoliai patiriami pirkėjo patalpose […]
5) pirkėjas perka žemės ūkio ir (ar) maisto produktus nesudaręs su šių produktų tiekėju rašytinės pirkimo–pardavimo sutarties pagal iš anksto su tiekėju sutartas sąlygas; […]
6) pirkėjas neteisėtai gauna, naudoja arba atskleidžia tiekėjo komercines paslaptis, kaip nustatyta Lietuvos Respublikos komercinių paslapčių teisinės apsaugos įstatyme;
7) pirkėjas grasina imtis arba imasi komercinių atsakomųjų veiksmų dėl tiekėjo, kai tiekėjas naudojasi savo sutartinėmis arba teisės aktuose nustatytomis teisėmis, be kit […]
8) pirkėjas reikalauja, kad tiekėjas kompensuotų išlaidas, susijusias su vartotojų skundų dėl tiekėjo žemės ūkio ir maisto produktų pardavimo nagrinėjimu, nors dėl to nėr […]
5. Šio straipsnio 1 dalyje nurodyti draudimai nedaro poveikio:
1) pasekmėms, susijusioms su Atsiskaitymo už žemės ūkio produkciją įstatyme nurodytais pavėluotais mokėjimais už parduotą žemės ūkio produkciją ir žalos atlyginimo priemo […]
2) galimybei pirkėjui ir tiekėjui susitarti dėl vertės pasidalijimo sąlygų, kaip nustatyta Reglamento (ES) Nr. 1308/2013 172a straipsnyje.
6. Šio straipsnio 1 dalyje nurodyti draudimai netaikomi mokėjimams:
1) kuriuos pirkėjas atlieka tiekėjui, kai tokie mokėjimai atliekami įgyvendinant Vaisių ir daržovių bei pieno ir pieno produktų vartojimo skatinimo vaikų ugdymo įstaigose […]
2) pagal vyno gamybai skirtų vynuogių arba misos tiekėjų ir jų tiesioginių pirkėjų tiekimo sutartis, jeigu:
>>> a) į standartines sutartis, kurias iki 2019 m. sausio 1 d. Europos Sąjungos valstybė narė padarė privalomas pagal Reglamento (ES) Nr. 1308/2013 164 straipsnį, įtraukiamos konkrečios prekybos sandoriuose nurodytos mokėjimo sąlygos ir kad nuo tos datos Europos Sąjungos valstybės narės atnaujins šį standartinių sutarčių taikymo pratęsimą be esminių mokėjimo sąlygų pakeitimų, kurie būtų nepalankūs vynuogių arba misos tiekėjams, ir
b) vyno gamybai skirtų vynuogių arba misos tiekėjų ir jų tiesioginių pirkėjų tiekimo sutartys bus daugiametės arba taps daugiametės.
7. Draudžiama bet kuri toliau nurodyta prekybos praktika ir paslaugų, susijusių su žemės ūkio ir maisto produktų pardavimu ir nurodytų šios dalies 1, 2, 4, 5 ir 6 punktuo […]
1) pirkėjas grąžina neparduotus žemės ūkio ir maisto produktus tiekėjui nesumokėjęs jam už tuos neparduotus produktus arba nesumokėjęs už tų neparduotų produktų pašalinim […]
2) tiekėjas turi tiesiogiai arba netiesiogiai sumokėti mokestį, kad galėtų savo parduodamus žemės ūkio ir maisto produktus pirkėjo patalpose sandėliuoti, demonstruoti arb […]
3) pirkėjas reikalauja, kad tiekėjas tiesiogiai arba netiesiogiai padengtų visas su žemės ūkio ir maisto produktams taikomomis nuolaidomis susijusias išlaidas arba jų dal […]
4) pirkėjas reikalauja, kad tiekėjas tiesiogiai arba netiesiogiai mokėtų arba kitokiu būdu atlygintų už pirkėjo vykdomą žemės ūkio ir maisto produktų reklamą;
5) pirkėjas reikalauja, kad tiekėjas tiesiogiai arba netiesiogiai mokėtų arba kitokiu būdu atlygintų už pirkėjo vykdomą žemės ūkio ir maisto produktų rinkodarą;
6) tiekėjas turi tiesiogiai arba netiesiogiai sumokėti mokestį už tai, kad pirkėjas naujai įrengia ar atnaujina patalpas, naudojamas tiekėjo produktų pardavimui.
8. Šio straipsnio 7 dalies 3 punkte nurodyta prekybos praktika yra draudžiama, nebent pirkėjas iki jo inicijuoto žemės ūkio ir maisto produktų pardavimo skatinimo pradžio […]
9. Jeigu pirkėjas iš tiekėjo reikalauja mokesčio:
1) šio straipsnio 7 dalies 2, 3, 4, 5 ir 6 punktuose nurodytais atvejais pirkėjui teikiant paslaugas tiekėjui, tiekėjo prašymu pirkėjas privalo raštu pateikti tiekėjui in […]
2) šio straipsnio 7 dalies 2, 4, 5 ir 6 punktuose nurodytais atvejais pirkėjui teikiant paslaugas tiekėjui, tiekėjo prašymu pirkėjas privalo raštu pateikti tiekėjui dar i […]
10. Šio straipsnio 1, 4 ir 7 dalyse nustatyti draudimai yra privalomi, nepriklausomai nuo šalių sudarytai pirkimo–pardavimo sutarčiai taikytinos teisės.

### xbb4bd6c8127
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2019-01-01 ankstesnis už priėmimo datą 2021-06-17 | limit: 2019-01-01, adopted: 2021-06-17

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
160 straipsnis. Nemokumo administratoriaus padėjėjai
1. Administratoriaus padėjėjas pagal Įmonių bankroto įstatymą nuo 2020 m. sausio 1 d. laikomas nemokumo administratoriaus padėjėju.
2. Į nemokumo administratoriaus padėjėjo darbo patirtį yra įskaitomas laikas, kurį jis buvo administratoriaus padėjėju pagal Įmonių bankroto įstatymą per paskutinius 3 metus iki 2019 m. gruodžio 31 d.
>>> 3. Į nemokumo administratoriaus darbo patirtį, kurios yra reikalaujama įdarbinant nemokumo administratoriaus padėjėją, yra įskaitomas laikas, kurį jis turėjo teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (arba) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą.
4. Nemokumo administratorius, neatitinkantis šiame įstatyme nustatytų reikalavimų, būtinų siekiant įdarbinti nemokumo administratoriaus padėjėją, turi teisę tęsti iki 2019 m. gruodžio 31 d. sudarytas darbo sutartis su administratoriaus padėjėju, bet ne ilgiau kaip 2 metus nuo tokios darbo sutarties sudarymo dienos.

### e06a3299d464
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.

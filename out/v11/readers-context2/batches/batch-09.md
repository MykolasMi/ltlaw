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

## Lietuvos Respublikos akcinės bendrovės "Naftos terminalas" įstatinio kapitalo mažinimo įstatymas
Citing article, whole:
3 straipsnis. Įstatinio kapitalo mažinimo tvarka
1. Akcinės bendrovės „Naftos terminalas“ visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų dauguma gali priimti nutarimą mažinti bendrovės įstatinį kapitalą.
2. Akcinės bendrovės „Naftos terminalas“ įstatinis kapitalas mažinamas suma, kuri yra lygi jai nuosavybės teise priklausančių akcinės bendrovės „Klaipėdos nafta“ akcijų nominalių verčių sumai.
>>> 3. Įstatinio kapitalo mažinimo metu kiekvieno bendrovės akcininko anuliuojamų akcinės bendrovės „Naftos terminalas“ akcijų skaičius yra proporcingas visuotinio akcininkų susirinkimo, kuris priims nutarimą mažinti įstatinį kapitalą, dieną jam priklausančių akcinės bendrovės „Naftos terminalas“ akcijų skaičiui. Vietoj akcinės bendrovės „Naftos terminalas“ anuliuojamos vienos 1 lito nominalios vertės paprastosios vardinės akcijos akcininkui perduodama viena 1 lito nominalios vertės akcinės bendrovės „Klaipėdos nafta“ akcija. Valstybei, po šio perdavimo įgijus daugiau kaip 40 procentų balsų akcinės bendrovės „Klaipėdos nafta“ akcininkų susirinkime, netaikomi Vertybinių popierių rinkos įstatymo [[19 straipsnio]] reikalavimai.
4. Apie akcinės bendrovės „Naftos terminalas“ įstatinio kapitalo mažinimą kiekvienam bendrovės kreditoriui pranešama registruotu laišku bei viešai skelbiama du kartus darant ne mažesnę kaip 14 dienų pertrauką. Visuotinio akcininkų susirinkimo, priėmusio nutarimą mažinti akcinės bendrovės „Naftos terminalas“ įstatinį kapitalą, protokolas turi būti perduotas Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 5 darbo dienas nuo šio susirinkimo dienos.
5. Mažindama įstatinį kapitalą, akcinė bendrovė „Naftos terminalas“ privalo savo prievolių įvykdymą papildomai užtikrinti kiekvienam to pareikalavusiam savo kreditoriui, išskyrus Akcinių bendrovių įstatymo 54 straipsnio 9 dalyje numatytus atvejus. Papildomai užtikrinti prievolių įvykdymą gali reikalauti kreditorius, kurio teisės atsirado iki nutarimo dėl bendrovės įstatinio kapitalo mažinimo atskleidimo dienos.
6. Dėl įstatinio kapitalo sumažinimo akcinės bendrovės „Naftos terminalas“ įstatų pakeitimai Įmonių rejestre registruojami ne anksčiau kaip po 14 dienų po to, kai antrą kartą buvo viešai paskelbta apie įstatinio kapitalo mažinimą ir buvo suteiktos papildomos garantijos jų pareikalavusiems kreditoriams.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
______________

### cc306bd8f91a
Tool says: a law that is no longer in force is cited.
Details: „19 straipsnio“ → Lietuvos Respublikos vertybinių popierių rinkos įstatymas vertybinių popierių rinkos įstatymo
Reference: „19 straipsnio“ at 3 str. 3 d.
Register: the cited law is not in force since 2007-02-08.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vertybinių popierių rinkos įstatymas; būsena – negalioja; priimtas 1996-01-16; įsigaliojo 1996-02-21; nebegalioja nuo 2007-02-08 (https://e-tar.lt/portal/lt/legalAct/TAR.CF4B2155619D). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinės bendrovės "Naftos terminalas" įstatinio kapitalo mažinimo įstatymas

---

## Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas
Citing article, whole:
25 straipsnis. Likvidatoriaus kompetencija
1. Likvidatorius turi įmonės valdymo organų teises ir pareigas nuo jo paskyrimo dienos.
2. Be kitų šiame Įstatyme ir Civiliniame kodekse nustatytų pareigų, likvidatorius privalo:
1) pranešti juridinių asmenų registrui apie sprendimą likviduoti įmonę, pateikti sprendimą patvirtinantį dokumentą ir pranešti duomenis apie likvidatorių;
2) parengti įmonės likvidavimo pabaigos finansinę ataskaitą pagal paskutinės įmonės veiklos dienos iki likvidavimo pabaigos dienos duomenis;
3) baigti vykdyti įmonės prievoles, atsiskaityti su likviduojamos įmonės kreditoriais;
4) pareikšti reikalavimus įmonės skolininkams;
5) perduoti likusį įmonės turtą šio Įstatymo nustatyta tvarka;
6) sudaryti įmonės likvidavimo aktą;
>>> 7) perduoti dokumentus saugoti Archyvų įstatymo nustatyta tvarka;
8) pateikti juridinių asmenų registro tvarkytojui įmonės likvidavimo aktą, likvidavimo pabaigos finansinę ataskaitą bei kitus teisės aktų nustatytus dokumentus, reikalingus likviduotai įmonei išregistruoti.
Septintasis skirsnis
BAIGIAMOSIOS NUOSTATOS

### 88baff2dad57
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas

---

## Lietuvos Respublikos akcinės bendrovės "Alytaus tekstilė" akcijų įsigijimo įstatymas
Citing article, whole:
3 straipsnis. Valstybės turto investavimo sąlygos
1. Akcinės bendrovės „Alytaus tekstilė“ paprastosios vardinės akcijos įsigyjamos su fiziniais ir (ar) privačiais juridiniais asmenimis sudarant akcijų pirkimo-pardavimo sutartis.
2. Įsigyjama ne mažiau kaip 40 566 190 akcinės bendrovės „Alytaus tekstilė“ paprastųjų vardinių akcijų.
3. Įsigyjamų akcijų kaina nustatoma derybomis, atsižvelgiant į šio Įstatymo preambulėje nurodytus tikslus.
>>> 4. Akcijoms įsigyti investuojama ne daugiau kaip vienas milijonas litų, neskaitant išlaidų, reikalingų privalomam oficialiam pasiūlymui pagal Lietuvos Respublikos vertybinių popierių rinkos įstatymą įgyvendinti.
5. Vyriausybė turi teisę, atsižvelgdama į akcinės bendrovės „Alytaus tekstilė“ akcijas parduodančių fizinių ir (ar) privačių juridinių asmenų pasiūlytas sąlygas, priimti sprendimus dėl pirkimo-pardavimo sutarčių kitų sąlygų, įskaitant šias:
1) dėl prievolių pagal akcinės bendrovės „Alytaus tekstilė“ 4 969 877 akcijų paketo pirkimo-pardavimo sutartį, valstybės įmonės Valstybės turto fondo ir Asean Interests Limited pasirašytą 1998 m. rugsėjo 29 d. (atsižvelgiant į visus šios sutarties pakeitimus), pabaigos rašytiniu šalių susitarimu;
2) dėl atleidimo nuo visų ar dalies prievolių, atsiradusių pagal šios dalies 1 punkte nurodytą sutartį, įvykdymo.

### 922746eab1a1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2007-02-08: Lietuvos Respublikos vertybinių popierių rinkos įstatymas
Register: the cited law is not in force since 2007-02-08.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vertybinių popierių rinkos įstatymas; būsena – negalioja; priimtas 1996-01-16; įsigaliojo 1996-02-21; nebegalioja nuo 2007-02-08 (https://e-tar.lt/portal/lt/legalAct/TAR.CF4B2155619D). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinės bendrovės "Alytaus tekstilė" akcijų įsigijimo įstatymas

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
COMPLETE list of the article numbers printed on the official page of the cited law (67), read to the end; 7^1 is not among them: 1, 2, 3, 4, 5, 5^1, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 39^1, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 49^1, 50, 51, 52, 53, 54, 55, 56, 57, 57^1, 58, 58^1, 58^2, 58^3, 59, 60
Adopted / register number of the citing law: Lietuvos Respublikos pensijų kaupimo įstatymas

---

## Lietuvos Respublikos kredito unijų įstatymas
Citing article, whole:
75 straipsnis. Kredito unijos bankroto byla
1. Priėmus nutartį iškelti kredito unijos bankroto bylą, kredito unijos kreditoriai apie tai nedelsiant informuojami teismo nutartyje nustatytu būdu ir kredito unijos buveinės vietos spaudoje viešai paskelbiant bankroto bylą nagrinėjantį teismą, bylos numerį, bankrutuojančios kredito unijos rekvizitus, taip pat terminus, iki kada yra priimami kreditorių reikalavimai. Teismas šioje dalyje nustatytus veiksmus gali pavesti atlikti kredito unijos administratoriui.
2. Kredito unijos administratorių pateikdama pareiškimą dėl bankroto bylos iškėlimo kredito unijai arba teismo prašymu siūlo teismui priežiūros institucija.
>>> 3. Kredito unijos administratorius parenkamas priežiūros institucijos nustatyta tvarka, vertinant jo kvalifikaciją (išsilavinimo lygį ir pobūdį, ryšį su kredito unijos veiklos pobūdžiu, žinias apie finansų rinkas, kredito įstaigos apskaitos ir valdymo ypatumus), profesinės veiklos ar darbo patirtį, taip pat ir kredito įstaigų bankroto procesų vykdymo ar panašaus pobūdžio darbo patirtį, gebėjimą užtikrinti sklandžią kredito unijos bankroto administravimo eigą (planuojamus pasitelkti konkrečiame bankroto procese darbuotojus, padėjėjus, paslaugų teikėjus ir kitus išteklius), nepriekaištingą reputaciją ir nešališkumą, kaip tai apibrėžta Juridinių asmenų nemokumo įstatyme, jam galiojančias poveikio priemones, atsižvelgiant į kredito unijos turtą, veiklos mastą ir sudėtingumą.
4. Teismas paskiria priežiūros institucijos pasiūlytą administratorių kredito unijos administratoriumi, jeigu jis vadovaujantis Juridinių asmenų nemokumo įstatymu gali būti paskirtas nemokumo administratoriumi ir teismui kartu su prašymu paskirti kredito unijos administratorių yra pateiktas sutikimas – deklaracija, kurio turiniui mutatis mutandis taikomi Juridinių asmenų nemokumo įstatyme nustatyti reikalavimai.
5. Teismo nutartis paskirti kredito unijos administratorių Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka gali būti skundžiama teismui.
6. Kredito unijos administratorius kreditorių susirinkimo ar kreditorių komiteto nustatyta tvarka parengia kredito unijos bankroto proceso planą, kuriame turi būti nurodyta:
1) numatoma kredito unijos bankroto proceso trukmė;
2) vykdant kredito unijos bankroto procesą siekiami pajamų, išlaidų, kreditorių reikalavimų dengimo rodikliai;
3) numatomos pajamos iš kredito unijos turto realizavimo ir turto realizavimo terminai;
4) kredito unijos teisminių ginčų prognozė (teisminių ginčų pabaigos terminai, teisminių ginčų sąnaudų ir naudos analizė);
5) kredito unijos bankroto procesui administruoti reikalingų išteklių (žmogiškųjų, materialinių, finansinių) prognozė;
6) kita, kredito unijos administratoriaus nuomone, svarbi informacija.
7. Kredito unijos administratorius teikia kreditorių susirinkimui ar kreditorių komitetui kredito unijos bankroto proceso plano įgyvendinimo ataskaitas kreditorių susirinkimo ar kreditorių komiteto nustatyta tvarka.
8. Kredito unijos bankroto proceso administravimo išlaidas sudaro visos bankroto proceso metu patiriamos išlaidos (išskyrus kredito unijos ūkinės komercinės veiklos išlaidas):
1) atlygis kredito unijos administratoriui;
2) su darbo santykiais susijusios išmokos kredito unijos darbuotojams (įskaitant mokesčius, apskaičiuojamus nuo susijusių su darbo santykiais išmokų), kurie dalyvauja administruojant bankroto procesą, išskyrus darbuotojus, dalyvaujančius kredito unijos komercinėje veikloje;
3) kredito unijos audito, turto įvertinimo atlikimo, teisinių ir kredito unijos kreditorių susirinkimo patvirtintų ekspertų ar specialistų paslaugų išlaidos;
4) turto išieškojimo, saugojimo, pardavimo, perdavimo išlaidos;
5) kredito unijos dokumentų sutvarkymo ir saugotinų kredito unijos dokumentų perdavimo archyvui išlaidos;
6) bylinėjimosi išlaidos, kurias patiria kredito unija ir kurias kredito unija turi atlyginti kitiems byloje dalyvaujantiems asmenims;
7) organizacinės ir kitos kreditorių susirinkimo ar kreditorių komiteto patvirtintos išlaidos.
9. Kredito unijos bankroto proceso administravimo išlaidos, įskaitant ir atlygį kredito unijos administratoriui, nustatomos ir apmokamos kreditorių susirinkimo ar kreditorių komiteto nustatyta tvarka. Kredito unijos bankroto proceso administravimo išlaidų sąmata tvirtinama Juridinių asmenų nemokumo įstatyme nustatyta tvarka.
10. Kredito unijos administratoriaus minimali profesinės civilinės atsakomybės privalomojo draudimo suma yra 300 000 eurų vienam draudžiamajam įvykiui ir 1 000 000 eurų visiems draudžiamiesiems įvykiams per metus. Dėl draudžiamojo įvykio išmokėjus draudimo išmoką ir sumažėjus draudimo sumai, kredito unijos administratorius privalo per vieną mėnesį apsidrausti profesinę civilinę atsakomybę, kad būtų atkurta privalomoji minimali draudimo suma.
11. Teismo nustatytas terminas, iki kada kredito unijos kreditoriai turi teisę pareikšti savo reikalavimus, turi būti ne ilgesnis kaip 3 mėnesiai nuo teismo nutarties iškelti bankroto bylą įsiteisėjimo dienos.
12. Teismui priėmus nutartį iškelti kredito unijai bankroto bylą:
1) draudžiama vykdyti visas finansines prievoles, neįvykdytas iki bankroto bylos iškėlimo, įskaitant palūkanų, netesybų, mokesčių ir kitų privalomųjų įmokų mokėjimą, išieškoti skolas iš bankrutuojančios kredito unijos teismo ar ne ginčo tvarka;
2) nutraukiamas netesybų ir palūkanų už visas kredito unijos prievoles, tarp jų už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą, skaičiavimas. Negali būti nustatoma priverstinė hipoteka.
13. Šio straipsnio 12 dalies 1 punkte nustatyti draudimai netaikomi įstatymų, reglamentuojančių mokėjimų ir vertybinių popierių atsiskaitymo sistemų funkcionavimą, ir kitų įstatymų nustatytais atvejais, kai yra tiesiogiai nurodyta, kad kredito unija privalo vykdyti prievoles po teismo nutarties iškelti bankroto bylą priėmimo.
14. Jeigu kredito unijos, kuriai iškelta bankroto byla, kreditorių pagal teismo patvirtintą sąrašą yra daugiau kaip 50, visas Juridinių asmenų nemokumo įstatyme nustatytas kreditorių susirinkimo teises, išskyrus teisę sudaryti ir keisti kreditorių komitetą, turi tik kreditorių komitetas. Kreditorių komitetas sudaromas iš ne daugiau kaip 15 narių. Vienas iš kreditorių komiteto narių turi būti Lietuvos Respublikos Vyriausybės paskirtas juridinis asmuo, įgyvendinantis valstybės politiką indėlių ir įsipareigojimų investuotojams draudimo srityje.
15. Kredito unijos administratorius privalo priežiūros institucijai jos nustatyta tvarka ir terminais reguliariai teikti informaciją apie kredito unijos bankroto proceso eigą.
16. Iškėlus kredito unijos bankroto bylą, taikos sutartis negali būti sudaroma.

### f2c462ce0a80
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „eigą nepriekaištingą reputaciją ir nešališkumą“ apibrėžiama pagal  juridinių asmenų nemokumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 1. Fizinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu: | 2. Juridinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu:
Adopted / register number of the citing law: Lietuvos Respublikos kredito unijų įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
156 straipsnis. Nemokumo administratorių rūmų steigimas
1. Nemokumo administratorių rūmai steigiami Civilinio kodekso ir Asociacijų įstatymo nustatyta tvarka.
>>> 2. Nemokumo administratorių rūmų steigėjai yra fiziniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (ar) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą.
3. Nemokumo administratorių rūmų steigimą organizuoja priežiūros institucija.
4. Priežiūros institucija per 2 mėnesius nuo šio straipsnio įsigaliojimo dienos pateikia steigėjams siūlymus dėl Nemokumo administratorių rūmų steigimo sutarties, Nemokumo administratorių rūmų įstatų projektų ir sušaukia steigiamąjį susirinkimą.
5. Nemokumo administratorių rūmų steigėjai steigiamajame susirinkime priima Nemokumo administratorių rūmų įstatus, išrenka Nemokumo administratorių rūmų prezidiumo pirmininką ir narius, taip pat 3 Nemokumo administratorių garbės teismo narius, patvirtina Nemokumo administratorių rūmų nario mokesčio ir asocijuoto nario mokesčio dydžius.
6. Juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (ar) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. tampa Nemokumo administratorių rūmų asocijuotais nariais.

### eecb1b975e57
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas
Citing article, whole:
10 straipsnis. Valdyba
1. Įmonės valdyba sudaroma, jeigu tai nustatyta įmonės įstatuose. Valdyba sudaroma 4 metams iš ne mažiau kaip 5 narių. Valdybai vadovauja valdybos pirmininkas, kurį iš savo narių renka valdyba.
TAR pastaba. 10 straipsnio 1 dalies nuostatos taikomos valstybės ir savivaldybės įmonėse sudarant naują valdybą. Iki įstatymo Nr. XII-2465 įsigaliojimo (2017-01-01) sudaryta valdyba atlieka savo funkcijas iki kadencijos, kuriai ji buvo sudaryta, pabaigos arba iki bus sudaryta nauja valdyba.
2. Valdybos nariais turi būti skiriami:
>>> 1) valstybės tarnautojai, atitinkantys Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo [[23^1 straipsnio 5 dalyje]] nurodytus bendruosius reikalavimus ir įmonės savininko teises ir pareigas įgyvendinančios institucijos nustatytus specialiuosius reikalavimus;
>>> 2) kiti fiziniai asmenys (nepriklausomi nariai), kurių skaičius įmonėje turi sudaryti ne mažiau kaip 1/2 įmonės įstatuose nurodyto valdybos narių skaičiaus ir kurie mutatis mutandis atitinka Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo [[23^1 straipsnio 5 ir 7 dalyse]] nurodytus bendruosius ir nepriklausomumo reikalavimus, taip pat įmonės savininko teises ir pareigas įgyvendinančios institucijos nustatytus specialiuosius reikalavimus;
>>> 3) darbuotojų atstovai, kurių skaičius įmonėje turi sudaryti ne mažiau kaip 1/5 įmonės įstatuose nurodyto valdybos narių skaičiaus, bet kurių turi būti ne mažiau kaip vienas ir kurie atitinka Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo [[23^1 straipsnio 5 dalyje]] nurodytus bendruosius reikalavimus ir įmonės savininko teises ir pareigas įgyvendinančios institucijos nustatytus specialiuosius reikalavimus.
3. Valdybos nariu gali būti skiriamas ir įmonės vadovas.
4. Neteko galios nuo 2022-12-22
5. Neteko galios nuo 2022-12-22
6. Specialiuosius reikalavimus valdybos nariams nustato įmonės savininko teises ir pareigas įgyvendinanti institucija.
7. Neteko galios nuo 2022-12-22
8. Neteko galios nuo 2022-12-22
9. Įmonės savininko teises ir pareigas įgyvendinanti institucija, turėdama duomenų, keliančių pagrįstų abejonių dėl kandidato į valdybos narius ar valdybos nario atitikties šiame Įstatyme ir kituose teisės aktuose nustatytiems reikalavimams, turi teisę motyvuotu rašytiniu prašymu kreiptis į teisėsaugos, kontrolės ir kitas institucijas, įstaigas ar įmones, kad šios pateiktų apie tokį asmenį jų turimą informaciją. Institucijos, įstaigos ir įmonės tokią informaciją turi pateikti ne vėliau kaip per 5 darbo dienas nuo prašymo pateikti tokią informaciją gavimo dienos, jeigu teisės aktuose nenustatyta kitaip.
10. Įmonės savininko teises ir pareigas įgyvendinanti institucija gali atšaukti visus ar pavienius valdybos narius nepasibaigus laikotarpiui, kuriam valdyba buvo sudaryta. Jeigu atšaukiami ar atsistatydina pavieniai valdybos nariai, pavieniai valdybos nariai skiriami į valdybą iki veikiančios valdybos laikotarpio, kuriam ji buvo sudaryta, pabaigos.
11. Paaiškėjus, kad valdybos narys neatitinka bendrųjų, specialiųjų ir (ar) nepriklausomumo reikalavimų, jis turi būti atšauktas iš valdybos.
12. Valdyba:
1) nustato įmonės struktūrą;
2) teikia įmonės savininko teises ir pareigas įgyvendinančiai institucijai išvadas dėl įmonės veiklos strategijos projekto, dėl įmonės paskirstytinojo pelno (nuostolių) paskirstymo projekto, dėl įmonės metinių pajamų ir išlaidų sąmatų, metinių turto įsigijimo ir skolinimosi planų, taip pat dėl ataskaitinių finansinių metų įmonės vadovybės ataskaitos;
3) tvirtina įmonės darbuotojų apmokėjimo ir skatinimo taisykles;
4) nustato įmonės veiklos rodiklius, jeigu šiuos rodiklius nustatyti įstatuose nėra priskirta įmonės savininko teises ir pareigas įgyvendinančios institucijos kompetencijai;
5) priima sprendimus dėl įmonės filialų ir atstovybių steigimo ir jų veiklos nutraukimo;
6) atlieka kitas šiame Įstatyme ir įmonės įstatuose valdybos kompetencijai priskirtas funkcijas.
13. Valdybos nariai veiklą pradeda nuo sprendime dėl jų paskyrimo nurodytos dienos.
14. Jeigu valdyba nesudaroma, šio straipsnio 12 dalies 1, 4 ir 5 punktų nuostatos priskiriamos įmonės savininko teises ir pareigas įgyvendinančios institucijos kompetencijai. Kitas valdybos kompetencijai priskirtas funkcijas, išskyrus šio straipsnio 12 dalies 2 punkte nustatytą funkciją, atlieka įmonės vadovas.
15. Valdyba gali priimti sprendimus ir jos posėdis laikomas įvykusiu, kai posėdyje dalyvauja daugiau kaip pusė valdybos narių. Valdybos narys už ar prieš sprendimą gali balsuoti iš anksto raštu įmonės įstatuose nustatyta tvarka. Iš anksto raštu balsavę valdybos nariai laikomi dalyvaujančiais posėdyje svarstant klausimus, dėl kurių šie valdybos nariai balsavo raštu. Valdybos sprendimas yra priimtas, jeigu už jį balsavo 2/3 ar daugiau posėdyje dalyvavusių valdybos narių.
16. Valdyba veikia pagal jos patvirtintą darbo reglamentą.
17. Už veiklą valdyboje jos nariams atlyginama įmonės lėšomis Vyriausybės nustatyta tvarka. Valdybos nariui išmokama suma per mėnesį negali būti didesnė kaip 1/5 įmonės vadovo vidutinio mėnesinio darbo užmokesčio.
18. Valdybos nariai privalo saugoti įmonės komercines (gamybines) paslaptis, konfidencialią informaciją, kurią sužinojo būdami valdybos nariais ir kuri buvo nurodyta kaip konfidenciali informacija.

Cited law (Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas): there is no heading „23^1 straipsnis“ in the law today.
Straipsnio „23^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 22, 23, 24 (iš viso antraščių: 27).

### f43443328305
Tool says: the cited place does not exist in the other law.
Details: „23^1 straipsnio 5 dalyje“ → Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas 23^1
Reference: „23^1 straipsnio 5 dalyje“ at 10 str. 2 d. 1 p.
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 23^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas

### 46bd9a4eaa07
Tool says: the cited place does not exist in the other law.
Details: „23^1 straipsnio 5 ir 7 dalyse“ → Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas 23^1
Reference: „23^1 straipsnio 5 ir 7 dalyse“ at 10 str. 2 d. 2 p.
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 23^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas

### 79534f287bf5
Tool says: the cited place does not exist in the other law.
Details: „23^1 straipsnio 5 dalyje“ → Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas 23^1
Reference: „23^1 straipsnio 5 dalyje“ at 10 str. 2 d. 3 p.
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 23^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas

---

## Lietuvos Respublikos kompensacijų nepriklausomybės gynėjams, nukentėjusiems nuo 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos, bei jų šeimoms įstatym
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato kompensacijų už vieno būsto, kuriame deklaruota asmens gyvenamoji vieta, šildymą, karštą vandenį, geriamąjį vandenį ir nuotekas, dujas, kietąjį ir skystąjį kurą, elektros energiją, laidinio telefono abonentinį (mėnesinį) mokestį, žemės, esančios po daugiaaukščiu gyvenamuoju namu, mokestį ir kitas paslaugas (toliau – kompensacijos už būstą) nepriklausomybės gynėjams, nukentėjusiems nuo 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos (toliau – nepriklausomybės gynėjai), bei jų šeimoms, taip pat laidojimo išlaidų kompensacijos mirus nepriklausomybės gynėjui, pripažintam nedarbingu ar iš dalies darbingu (iki 2005 m. liepos 1 d. – invalidu) dėl 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos (toliau – laidojimo išlaidų kompensacija), teikimo sąlygas, tvarką ir dydį.
2. Kompensacijos už būstą teikiamos:
1) žuvusių nepriklausomybės gynėjų šeimoms (tėvams (įtėviams), sutuoktiniams, vaikams (įvaikiams) iki 18 metų bei pilnamečiams vaikams, kurie mokosi pagal bendrojo ugdymo programą, pirmą kartą įgyja pirmąją kvalifikaciją pagal formaliojo profesinio mokymo programą arba studijuoja aukštojoje mokykloje pagal nuolatinių ar ištęstinių studijų programą ir pirmą kartą įgyja bakalauro ar magistro laipsnį, – iki mokymosi ar studijų pagal šias programas baigimo (išskyrus bendrojo ugdymo programų mokinius, turinčius teisę gauti kompensacijas iki tų metų, kuriais jie baigia mokytis pagal šias programas, rugpjūčio 31 d.), tačiau ne vyresniems negu 24 metų);
2) nepriklausomybės gynėjams, kurie buvo sunkiai ar apysunkiai sužaloti;
3) nepriklausomybės gynėjams, kurie pripažinti nedarbingais ar iš dalies darbingais (iki 2005 m. liepos 1 d. – invalidais) dėl 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos, ir jų šeimoms (kartu gyvenantiems sutuoktiniams ir vaikams (įvaikiams) iki 18 metų bei pilnamečiams vaikams, kurie mokosi pagal bendrojo ugdymo programą, pirmą kartą įgyja pirmąją kvalifikaciją pagal formaliojo profesinio mokymo programą arba studijuoja aukštojoje mokykloje pagal nuolatinių ar ištęstinių studijų programą ir pirmą kartą įgyja bakalauro ar magistro laipsnį, – iki mokymosi ar studijų pagal šias programas baigimo (išskyrus bendrojo ugdymo programų mokinius, turinčius teisę gauti kompensacijas iki tų metų, kuriais jie baigia mokytis pagal šias programas, rugpjūčio 31 d.), tačiau ne vyresniems negu 24 metų).
>>> 3. Laidojimo išlaidų kompensacija skiriama nepriklausomybės gynėją laidojančiam asmeniui, kaip ši sąvoka apibrėžta Lietuvos Respublikos paramos mirties atveju įstatyme.

### 30d265953cc7
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „skiriama nepriklausomybės gynėją laidojančiam asmeniui“ apibrėžiama pagal  paramos mirties atveju įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: none found in the whole law
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų nepriklausomybės gynėjams, nukentėjusiems nuo 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos, bei jų šeimoms įstatymas

---

## Lietuvos Respublikos miškų įstatymas
Citing article, whole:
4^1 straipsnis. Pirmumo teisė įsigyti privačią miškų ūkio paskirties žemę
1. Pirmumo teisę įsigyti privačią miškų ūkio paskirties žemę už tokią pat kainą ir kitomis tokiomis pat sąlygomis, išskyrus atvejus, kai ši žemė parduodama iš viešųjų varžytynių, pagal šią eilės tvarką turi:
1) žemės sklypo bendraturčiai – Lietuvos Respublikos civilinio kodekso (toliau – Civilinis kodeksas) 4.79 straipsnyje nustatyta tvarka;
2) asmuo, nuosavybės teise turintis miškų ūkio paskirties žemės sklypą, kuris ribojasi su parduodamu miškų ūkio paskirties žemės sklypu.
>>> 2. Pirmumo teisę (išskyrus atvejus, kai pirmumo teise pasinaudoja žemės sklypo bendraturčiai Civilinio kodekso 4.79 straipsnyje nustatyta tvarka) įsigyti privačią miškų ūkio paskirties žemę, kuri yra valstybinių parkų konservacinio, ekologinės apsaugos ir rekreacinio prioriteto zonose, valstybiniuose draustiniuose ir kitose saugomose teritorijose, kurioms suteiktas Natura 2000 statusas, arba kuri ribojasi su valstybinės reikšmės mišku, už tokią pat kainą ir kitomis tokiomis pat sąlygomis turi valstybė. Kaina, kurią valstybė gali mokėti už perkamus privačios žemės sklypus, negali viršyti šių žemės sklypų vidutinės rinkos vertės, apskaičiuotos atliekant vertinimą masiniu būdu Vyriausybės įgaliotos institucijos nustatyta tvarka, arba rinkos vertės, apskaičiuotos taikant Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nustatytą individualų turto vertinimą, jeigu pastaroji vertė yra didesnė.
3. Miškų ūkio paskirties žemės sklypo savininkas apie sprendimą parduoti miškų ūkio paskirties žemės sklypą praneša pasirinktam notarui arba Nacionalinės žemės tarnybos teritoriniam padaliniui pagal parduodamo miškų ūkio paskirties žemės sklypo buvimo vietą. Pranešime apie sprendimą parduoti miškų ūkio paskirties žemės sklypą žemės savininkas privalo nurodyti pardavimo sąlygas. Miškų ūkio paskirties žemės sklypo savininkui draudžiama nustatyti žemės sklypo pardavimo sąlygą, numatančią, kad šio straipsnio 1 ar 2 dalyje nurodytas pirmumo teisę turintis asmuo gali pirmumo teise įsigyti parduodamą miškų ūkio paskirties žemės sklypą tik su kitais parduodamais miškų ūkio paskirties žemės sklypais, išskyrus atvejus, kai parduodami miškų ūkio paskirties žemės sklypai ribojasi. Jeigu miškų ūkio paskirties žemės sklypo savininko pranešimas apie sprendimą parduoti miškų ūkio paskirties žemės sklypą pateikiamas notarui, šis ne vėliau kaip per 2 darbo dienas nuo jo gavimo dienos pranešimą perduoda Nacionalinės žemės tarnybos teritoriniam padaliniui pagal parduodamo žemės sklypo buvimo vietą. Kai parduodama bendrosios nuosavybės teise valdoma žemės sklypo dalis, pranešimas apie sprendimą parduoti miškų ūkio paskirties žemės sklypo dalį Nacionalinės žemės tarnybos teritoriniam padaliniui teikiamas, kai Civilinio kodekso 4.79 straipsnyje nustatyta tvarka pirmumo teise pirkti žemės sklypą nepasinaudoja to žemės sklypo bendraturtis.
4. Kai pirmumo teisę įsigyti parduodamą miškų ūkio paskirties žemės sklypą turi valstybė, sprendimą pirkti šį žemės sklypą ar atsisakyti jį pirkti valstybės vardu turi priimti Nacionalinės žemės tarnybos vadovas per 30 dienų nuo šio straipsnio 3 dalyje nurodyto pranešimo gavimo dienos. Kitu atveju Nacionalinės žemės tarnybos teritorinis padalinys apie parduodamą miškų ūkio paskirties žemės sklypą, pardavimo sąlygas ir sąlygas, kuriomis asmenys gali pasinaudoti pirmumo teise įsigyti parduodamą žemę, ne vėliau kaip per 5 darbo dienas nuo šio straipsnio 3 dalyje nurodyto žemės sklypo savininko pranešimo gavimo dienos raštu praneša asmenims, kurių nuosavybės teise turimi žemės sklypai ribojasi su parduodamu miškų ūkio paskirties žemės sklypu. Šie asmenys sutikimą pirkti miškų ūkio paskirties žemės sklypą ar atsisakymą jį pirkti turi pateikti Nacionalinės žemės tarnybos teritoriniam padaliniui ne vėliau kaip per 15 darbo dienų nuo pranešimo gavimo dienos.
5. Nacionalinės žemės tarnybos teritorinis padalinys, gavęs šio straipsnio 4 dalyje nurodytą rašytinį sutikimą pirkti žemės sklypą, ne vėliau kaip per 5 darbo dienas nuo termino, per kurį asmenys, pageidaujantys pasinaudoti pirmumo teise pirkti miškų ūkio paskirties žemės sklypą, galėjo pateikti sutikimą jį pirkti, pabaigos dienos išduoda pažymą, kad šis žemės sklypas parduodamas šio straipsnio nustatyta tvarka pirmumo teise turinčiam jį pirkti asmeniui. Kai pirkti parduodamą miškų ūkio paskirties žemės sklypą pirmumo teise pageidauja keli vienodą pirmumo teisę turintys asmenys, šioje pažymoje išvardijami visi vienodą pirmumo teisę turintys asmenys ir žemės savininkas nusprendžia, kuriam asmeniui arba asmenims, kai parduodama keliems asmenims bendrosios nuosavybės teise, pasiūlytomis sąlygomis parduoti miškų ūkio paskirties žemės sklypą.
6. Kai turintys pirmumo teisę asmenys atsisako pirkti miškų ūkio paskirties žemės sklypą arba per nustatytą terminą nepateikia sutikimo pirkti miškų ūkio paskirties žemės sklypą, Nacionalinės žemės tarnybos teritorinis padalinys ne vėliau kaip per 5 darbo dienas nuo termino, per kurį asmenys, pageidaujantys pasinaudoti pirmumo teise pirkti miškų ūkio paskirties žemės sklypą, galėjo pateikti sutikimą jį pirkti, pabaigos dienos išduoda pažymą, kad siūlomo parduoti miškų ūkio paskirties žemės sklypo nepageidavo pirkti asmenys, turintys pirmumo teisę jį pirkti pagal šio straipsnio nuostatas, ir žemės savininkas šį žemės sklypą gali perleisti kitiems asmenims. Kai miškų ūkio paskirties žemės sklypas parduodamas kitiems asmenims už mažesnę kainą ir (ar) kitomis sąlygomis, negu buvo nurodyta pirminiame žemės savininko pranešime, šio straipsnio 3 dalyje nustatyta tvarka turi būti teikiamas pakartotinis pranešimas.
7. Jeigu žemės sklypas parduotas pažeidžiant pirmumo teisę jį pirkti, šio straipsnio 1 ir 2 dalyse nurodytas suinteresuotas asmuo per 3 mėnesius nuo sužinojimo apie miškų ūkio paskirties žemės sklypo pardavimą dienos arba nuo momento, kai galėjo apie tai sužinoti, turi teisę per teismą reikalauti, kad jam būtų perkeltos pirkėjo teisės ir pareigos.

### b391ec7510d2
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos miškų įstatymas

---

## Lietuvos Respublikos gyventojų ir būstų 2001 metų visuotinio surašymo įstatymas
Citing article, whole:
9 straipsnis. Atsakomybė už duomenų nepateikimą ar melagingų duomenų pateikimą
>>> ¶1 Surašymo metu atsisakiusieji pateikti savo asmens duomenis ar duomenis apie būstą arba pateikusieji melagingus duomenis atsako pagal Administracinių teisės pažeidimų kodekso [[173^2 straipsnį]].

### 66291df29ccf
Tool says: a law that is no longer in force is cited.
Details: „173^2 straipsnį“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „173^2 straipsnį“ at 9 str. 1 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų ir būstų 2001 metų visuotinio surašymo įstatymas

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
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

---

## Lietuvos Respublikos centrinių kredito unijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
68 straipsnis. Centrinės kredito unijos bankroto byla
1. Priėmus nutartį iškelti centrinei kredito unijai bankroto bylą, centrinės kredito unijos kreditoriai apie tai nedelsiant informuojami teismo nutartyje nustatytu būdu i […]
2. Centrinės kredito unijos administratorių pateikdama pareiškimą dėl bankroto bylos iškėlimo centrinei kredito unijai arba teismo prašymu siūlo teismui pertvarkymo insti […]
>>> 3. Centrinės kredito unijos administratorius atrenkamas pertvarkymo institucijos nustatyta tvarka, vertinant jo kvalifikaciją (išsilavinimo lygį ir pobūdį, ryšį su centrinės kredito unijos veiklos pobūdžiu, žinias apie finansų rinkas, kredito įstaigos apskaitos ir valdymo ypatumus), profesinės veiklos ar darbo patirtį, taip pat ir kredito įstaigų bankroto procesų vykdymo ar panašaus pobūdžio darbo patirtį, gebėjimą užtikrinti sklandžią centrinės kredito unijos bankroto administravimo eigą (planuojamus pasitelkti konkrečiame bankroto procese darbuotojus, padėjėjus, paslaugų teikėjus ir kitus išteklius), nepriekaištingą reputaciją ir nešališkumą, kaip tai apibrėžta Juridinių asmenų nemokumo įstatyme, jam galiojančias poveikio priemones, atsižvelgiant į centrinės kredito unijos turtą, veiklos mastą ir sudėtingumą.
4. Teismas paskiria pertvarkymo institucijos pasiūlytą administratorių centrinės kredito unijos administratoriumi, jeigu jis vadovaujantis Juridinių asmenų nemokumo įstat […]
5. Teismo nutartis paskirti centrinės kredito unijos administratorių gali būti skundžiama teismui Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka.
6. Centrinės kredito unijos administratorius kreditorių susirinkimo ar kreditorių komiteto nustatyta tvarka parengia centrinės kredito unijos bankroto proceso planą, kuri […]
1) numatoma centrinės kredito unijos bankroto proceso trukmė;
2) vykdant centrinės kredito unijos bankroto procesą siekiami pajamų, išlaidų, kreditorių reikalavimų dengimo rodikliai;
3) numatomos pajamos iš centrinės kredito unijos turto realizavimo ir turto realizavimo terminai;
4) centrinės kredito unijos teisminių ginčų prognozė (teisminių ginčų pabaigos terminai, teisminių ginčų sąnaudų ir naudos analizė);
5) centrinės kredito unijos bankroto procesui administruoti reikalingų išteklių (žmogiškųjų, materialinių, finansinių) prognozė;
6) kita, centrinės kredito unijos administratoriaus nuomone, svarbi informacija.
7. Centrinės kredito unijos administratorius teikia kreditorių susirinkimui ar kreditorių komitetui centrinės kredito unijos bankroto proceso plano įgyvendinimo ataskaita […]
8. Centrinės kredito unijos bankroto proceso administravimo išlaidas sudaro visos bankroto proceso metu patiriamos išlaidos (išskyrus centrinės kredito unijos ūkinės kome […]
1) atlygis centrinės kredito unijos administratoriui;
2) su darbo santykiais susijusios išmokos centrinės kredito unijos darbuotojams (įskaitant mokesčius, apskaičiuojamus nuo susijusių su darbo santykiais išmokų), kurie dal […]
3) centrinės kredito unijos audito, turto įvertinimo atlikimo, teisinių ir kitų kreditorių susirinkimo patvirtintų ekspertų ar specialistų paslaugų išlaidos;
4) turto išieškojimo, saugojimo, pardavimo, perdavimo išlaidos;
5) centrinės kredito unijos dokumentų sutvarkymo ir saugotinų centrinės kredito unijos dokumentų perdavimo archyvui išlaidos;
6) bylinėjimosi išlaidos, kurias patiria centrinė kredito unija ir kurias centrinė kredito unija turi atlyginti kitiems byloje dalyvaujantiems asmenims;
7) organizacinės ir kitos kreditorių susirinkimo ar kreditorių komiteto patvirtintos išlaidos, būtinos bankroto procesui administruoti.
9. Centrinės kredito unijos bankroto proceso administravimo išlaidos, įskaitant ir atlygį centrinės kredito unijos administratoriui, nustatomos ir apmokamos kreditorių su […]
10. Centrinės kredito unijos administratoriaus minimali profesinės civilinės atsakomybės privalomojo draudimo suma yra 300 000 eurų vienam draudžiamajam įvykiui ir 1 000  […]
11. Teismo nustatytas terminas, iki kada centrinės kredito unijos kreditoriai turi teisę pareikšti savo reikalavimus, turi būti ne ilgesnis kaip 3 mėnesiai nuo teismo nut […]
12. Teismui priėmus nutartį iškelti centrinei kredito unijai bankroto bylą:
1) draudžiama vykdyti visas finansines prievoles, neįvykdytas iki bankroto bylos iškėlimo, tarp jų – mokėti palūkanas, netesybas, mokesčius ir kitas privalomąsias įmokas, […]
2) nutraukiamas netesybų ir palūkanų už visas centrinės kredito unijos prievoles, tarp jų už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą, skaičiavimas. Nega […]
13. Šio straipsnio 12 dalies 1 punkte nustatyti draudimai netaikomi įstatymų, reglamentuojančių mokėjimų ir vertybinių popierių atsiskaitymo sistemų funkcionavimą, ir kit […]
14. Jeigu centrinės kredito unijos, kuriai iškelta bankroto byla, kreditorių pagal teismo patvirtintą sąrašą yra daugiau kaip 50, visas Juridinių asmenų nemokumo įstatyme […]
15. Centrinės kredito unijos administratorius privalo priežiūros institucijai jos nustatyta tvarka ir terminais reguliariai teikti informaciją apie centrinės kredito unij […]
16. Iškėlus centrinei kredito unijai bankroto bylą, taikos sutartis negali būti sudaroma.

### 3c1f8474f69c
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „eigą nepriekaištingą reputaciją ir nešališkumą“ apibrėžiama pagal  juridinių asmenų nemokumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 1. Fizinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu: | 2. Juridinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu:
Adopted / register number of the citing law: Lietuvos Respublikos centrinių kredito unijų įstatymas

---

## Lietuvos Respublikos miškų įstatymas
Citing article, whole:
9 straipsnis. Miško valdytojų, savininkų ir naudotojų pareigos
1. Miškai turi būti tvarkomi pagal nepertraukiamo naudojimo principą, kad mediena bei kiti miško ištekliai būtų nuolat tiekiami ir būtų išlaikyta metinė ar periodinė pusiausvyra tarp medienos prieaugio ir jos naudojimo masto.
2. Miško valdytojai, savininkai ir naudotojai privalo saugoti miškus nuo gaisrų, kenkėjų, ligų ir kitų neigiamų veiksnių, laiku ir tinkamai atkurti iškirstą mišką, mišką naudoti tokiais būdais, kurie padėtų mažinti neigiamą poveikį aplinkai, racionaliai ūkininkauti miško žemėje (miške), palaikyti dirvožemio našumą, saugoti biologinę įvairovę, laikytis įstatymų ir kitų teisės aktų nustatytų reikalavimų.
3. Miško naudotojai privalo sutvarkyti naudojant mišką sudarkytus miško plotus taip, kad jie tiktų naudoti pagal paskirtį, tausoti miško kelius, sausinimo sistemas ir kitus technologinius įrenginius, nepažeisti miško valdytojų, savininkų ir kitų naudotojų teisių bei teisėtų interesų.
4. Miško valdytojai ir naudotojai valstybiniuose miškuose privalo laikytis Nenukirsto valstybinio miško skyrimo ir pardavimo taisyklių. Šias taisykles tvirtina Vyriausybė. Valstybiniuose miškuose medienos ruošėjai per miško naudojimo leidime nustatytus terminus, įskaitant pratęstus terminus, privalo iškirsti mišką ir išvežti pagamintą medieną. Miško kirtimo ir pagamintos medienos išvežimo terminai, jeigu medienos ruošėjai pageidauja, pratęsiami iki 6 mėnesių. Per nustatytą terminą, įskaitant ir pratęstąjį, neiškirstas miškas ir neišvežta žaliavinė mediena neatlygintinai pereina miško valdytojui. Miško kirtimo ir pagamintos medienos išvežimo terminų nustatymą reglamentuoja Nenukirsto valstybinio miško skyrimo ir pardavimo taisyklės.
5. Miško savininkai privalo laikytis šio įstatymo, Privačių miškų tvarkymo ir naudojimo nuostatų bei kitų teisės aktų, taip pat privalomų vykdyti miškotvarkos projekto dalių – pagrindinių kirtimų dešimtmečio normos, miško atkūrimo bei aplinkosaugos reikalavimų.
6. Draudžiama atlikti kirtimus ir naudoti kitus miško išteklius negavus nustatyta tvarka išduoto leidimo, kai pagal galiojančius teisės aktus toks leidimas reikalingas.
7. Draudžiama ištraukti ar išvežti savavališkai iškirstus medžius ir krūmus, augusius miško žemėje, ir pagamintą apvaliąją medieną, jei tai pažeidžia aplinkos ministro nustatytą savavališkai iškirstų medžių ir krūmų, augusių miško žemėje, ir pagamintos apvaliosios medienos ištraukimo arba išvežimo tvarką.
>>> 8. Privačių miškų savininkai Aplinkos ministerijos ir Statistikos departamento nustatyta tvarka teikia informaciją ir statistikos duomenis apie miškų ūkio veiklą savo valdose.
9. Apvaliosios medienos ir nenukirsto miško matavimo ir tūrio nustatymo, apvaliosios medienos apskaitos, klasifikavimo ir ženklinimo tvarką nustato Aplinkos ministerija.

### 388cab808be7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Statistikos departamentas“, kuri paskutinį teisės aktą registre priėmė 2011-05-13
Register: „Statistikos departamentas“ adopted 63 acts, the first 2010-09-03, the last 2011-05-13.
Adopted / register number of the citing law: Lietuvos Respublikos miškų įstatymas

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
13^1^ straipsnis. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastras
1. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastras yra valstybės kadastras.
>>> 2. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastras steigiamas, reorganizuojamas ir likviduojamas Lietuvos Respublikos valstybės registrų įstatymo ir Lietuvos Respublikos Vyriausybės nustatyta tvarka. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastrą tvarko vadovaujančioji kadastro tvarkymo įstaiga – Lietuvos Respublikos aplinkos ministerija ir kadastro tvarkymo įstaiga – Aplinkos apsaugos agentūra.
3. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastre Lietuvos Respublikos Vyriausybės nustatyta tvarka registruojami šie paviršiniai vandens telkiniai:
1) upės, kurių ilgis ne mažesnis kaip 3 kilometrai arba baseino plotas ne mažesnis kaip 5 kvadratiniai kilometrai;
2) ežerai ir tvenkiniai, kurių vandens paviršiaus plotas ne mažesnis kaip 0,5 hektaro;
3) upės, ežerai, tvenkiniai, kanalai ir dirbtiniai nepratekami paviršiniai vandens telkiniai, priskirti valstybinės reikšmės vidaus vandens telkiniams arba kuriuose vykdomas valstybinis aplinkos monitoringas;
4) paviršiniai vandens telkiniai, jungiantys Lietuvos Respublikos upių, ežerų ir tvenkinių kadastro objektus, nurodytus šios dalies 1–3 punktuose.
Įstatymas papildytas straipsniu:

### 9f40e9bcf5ce
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2012-01-01: Lietuvos Respublikos valstybės registrų įstatymas
Register: the cited law is not in force since 2012-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės registrų įstatymas; būsena – negalioja; priimtas 1996-08-13; įsigaliojo 1996-09-13; nebegalioja nuo 2012-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.65532A74E296). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Lietuvos Respublikos individualių įmonių įstatymas
Citing article, whole:
13 straipsnis. Individualios įmonės likvidavimas
1. Individuali įmonė gali būti likviduojama Civilinio kodekso nustatytais juridinių asmenų likvidavimo pagrindais ir tvarka.
2. Nuo sprendimo likviduoti individualią įmonę priėmimo dienos individuali įmonė įgyja likviduojamos individualios įmonės statusą.
3. Individualios įmonės likvidatorius įgyja individualios įmonės vadovo teises ir pareigas nuo jo paskyrimo dienos, išskyrus Civiliniame kodekse nustatytus atvejus.
4. Be kitų šiame Įstatyme ir Civiliniame kodekse nustatytų pareigų, individualios įmonės likvidatorius privalo:
1) pranešti juridinių asmenų registrui apie sprendimą likviduoti individualią įmonę, pateikti sprendimą patvirtinantį dokumentą ir duomenis apie save (vardą, pavardę, asmens kodą, korespondencijos adresą) ne vėliau kaip pirmą viešo paskelbimo apie individualios įmonės likvidavimą dieną;
2) sudaryti likvidavimo laikotarpio pradžios individualios įmonės balansą;
3) baigti vykdyti individualios įmonės prievoles, atsiskaityti su likviduojamos individualios įmonės kreditoriais;
4) pareikšti reikalavimus individualios įmonės skolininkams;
5) perduoti individualios įmonės savininkui individualios įmonės turtą, likusį atsiskaičius su likviduojamos individualios įmonės kreditoriais, ir surašyti to turto perdavimo aktą;
>>> 6) perduoti individualios įmonės dokumentus saugoti Lietuvos Respublikos archyvų įstatymo nustatyta tvarka;
7) sudaryti individualios įmonės likvidavimo aktą. Individualios įmonės likvidavimo akte nurodomi kreditoriai ir debitoriai, pateikiama informacija apie atsiskaitymą su kreditoriais ir kitų prievolių įvykdymą, likusį turtą ir jo perdavimą savininkui ir patvirtinama, kad yra atlikti visi su individualios įmonės likvidavimu susiję veiksmai;
8) pateikti juridinių asmenų registrui individualios įmonės likvidavimo aktą ir kitus dokumentus, reikalingus individualiai įmonei išregistruoti.
5. Jeigu sprendimas likviduoti individualią įmonę atšaukiamas, dokumentas, patvirtinantis likvidavimo atšaukimą, turi būti pateiktas juridinių asmenų registrui.

### 160d4a01d8ea
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos individualių įmonių įstatymas

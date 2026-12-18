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

## Lietuvos Respublikos priešgaisrinės saugos įstatymas
Citing article, whole:
18 straipsnis. Vadovavimas gaisro gesinimui
>>> 1. Gaisro gesinimui tiesiogiai vadovauja gaisro gesinimo vadovas, kuris yra Valstybinės priešgaisrinės gelbėjimo tarnybos statutinis valstybės tarnautojas, turintis Priešgaisrinės apsaugos ir gelbėjimo departamento suteiktą operacinio vadovavimo teisę, išskyrus šio straipsnio [[6, 7 ir 8 dalyse]] nustatytus atvejus. Kai į gaisravietę pirmosios atvyksta kitos priešgaisrinės gelbėjimo pajėgos, tol, kol atvyks Valstybinės priešgaisrinės gelbėjimo tarnybos pajėgos, gaisro gesinimui vadovauja tam įgaliotas savivaldybės priešgaisrinės tarnybos, žinybinių priešgaisrinių pajėgų ar Priešgaisrinės apsaugos ir gelbėjimo departamento Ugniagesių gelbėtojų mokyklos valstybės tarnautojas arba darbuotojas.
2. Gaisro gesinimo vadovas gaisro metu tiesiogiai vadovauja visoms pajėgoms, dalyvaujančioms gesinant gaisrą, neatsižvelgdamas į jų priklausomybę. Gaisro gesinimo vadovas nustato gaisro gesinimo bei žmonių ir turto gelbėjimo darbų vykdymo tvarką, būdus, priemones bei darbų mastą.
3. Gaisro gesinimo vadovo ir kitų priešgaisrinių gelbėjimo pajėgų pareigūnų nurodymai gaisro gesinimo metu yra privalomi visiems gaisravietėje esantiems žmonėms. Gaisro gesinimo metu niekas negali trukdyti gaisro gesinimo vadovo ar kitų priešgaisrinių gelbėjimo pajėgų valstybės tarnautojų ir darbuotojų veiksmams. Gaisro gesinimo vadovo nurodymus turi teisę atšaukti tik pats vadovas.
4. Kilus dėl gaisro pavojui žmonių sveikatai, gyvybei, turtui ar aplinkai, gaisro gesinimo vadovas gali laikinai apriboti patekimą į tam tikrą teritoriją ar patalpą, duoti nurodymą evakuoti jose esančius žmones, sustabdyti atliekamus darbus, išjungti elektros ar kitokius įrenginius, apriboti ar uždrausti transporto priemonių eismą, pašalinti kliūtis, trukdančias patekti prie gaisravietės ir gesinti gaisrą.
5. Gaisro gesinimo vadovas atsako už žmonių, turto gelbėjimą bei gaisro gesinimą, už priešgaisrinių gelbėjimo pajėgų valstybės tarnautojų ir darbuotojų, taip pat kitų žmonių, dalyvaujančių gesinant gaisrą, saugumą.
6. Miškų gaisrų gesinimui vadovauja miškų urėdijos vadovo paskirti atsakingi asmenys. Kuršių nerijos miškų gaisrų gesinimui vadovauja Kuršių nerijos nacionalinio parko direkcijos vadovo paskirti atsakingi asmenys, iki atvyksta Valstybinės priešgaisrinės gelbėjimo tarnybos paskirtas statutinis valstybės tarnautojas, atsakingas už vadovavimą gaisro gesinimui.
7. Laivo gaisro gesinimui vadovauja laivo kapitonas arba jį pavaduojantis asmuo.
8. Gaisrų tarptautiniuose oro uostuose gesinimui vadovauja šių oro uostų tarnybų atsakingi darbuotojai.
V^1 SKYRIUS
SAVANORIAI UGNIAGESIAI IR JŲ VEIKLOS ORGANIZATORIAI

Cited place: in the same article, shown above.

### 59d0343031cf
Tool says: the cited place does not exist in the same law.
Details: „6, 7 ir 8 dalyse“ → Lietuvos Respublikos priešgaisrinės saugos įstatymas 18 str. 8 d.
Reference: „6, 7 ir 8 dalyse“ at 18 str. 1 d.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
45 straipsnis. Įstatinio kapitalo sumažinimas
1. Įstatinis kapitalas gali būti sumažinamas visuotinio akcininkų susirinkimo nutarimu, priimtu 2/3 balsų. Kai bendrovė turi išleidusi skirtingų klasių akcijas, visuotinis akcininkų susirinkimas gali sumažinti įstatinį kapitalą, jeigu tam pritaria atskirų klasių akcijų savininkai (taip pat ir neturintys balsavimo teisės) 2/3 tos klasės akcijų savininkų, dalyvavusių susirinkime, balsų. Jeigu bendrovė mažina įstatinį kapitalą šio straipsnio 2 dalies 2 punkte nurodytu atveju, tame pačiame visuotiniame akcininkų susirinkime galima nutarti didinti bendrovės įstatinį kapitalą papildomais įnašais išleidžiant naujų akcijų.
2. Įstatinis kapitalas gali būti mažinamas, kad būtų:
1) laisvos bendrovės lėšos visiems akcininkams išmokėtos proporcingai nuosavybės teise jiems priklausančių akcijų nominaliai vertei;
2) panaikinti bendrovės balanse įrašyti nuostoliai;
3) įvykdytas teismo sprendimas sumažinti įstatinį kapitalą;
4) už įsiskolinimus turtas perduotas valstybės, savivaldybių ar valstybinio socialinio draudimo fondo biudžetams (tokio dydžio, kokiu perduodamas turtas buvo įvertintas mažiau už bendrovės balanse apskaitytą buhalterinę jo vertę);
TAR pastaba. 45 straipsnio 2 dalies 4 ir 5 punktai galioja iki 2000 m. gruodžio 31 d.
5) Vyriausybės nustatyta tvarka ištaisytos įstatinio kapitalo formavimo ar didinimo metu padarytos klaidos (jei akcininkai, kurių akcijų skaičius mažinamas, su tuo raštiškai sutinka), taip pat kad gamybinės ir inžinerinės infrastruktūros objektai, socialiniai objektai, pastatai (jų dalys) būtų perduoti valstybės ar savivaldybių nuosavybėn jų funkcijoms vykdyti. Šiuo atveju atitinkamai sumažinamas valstybei ar savivaldybei nuosavybės teise priklausančių akcijų skaičius, išskyrus atvejus, kai, sumažinus įstatinį kapitalą, valstybei ar savivaldybei, turėjusiai daugiau kaip 1/2 visų balsų, liktų 1/2 ar mažiau kaip 1/2 visų balsų.
TAR pastaba. 45 straipsnio 2 dalies 4 ir 5 punktai galioja iki 2000 m. gruodžio 31 d.
3. Įstatinis kapitalas gali būti sumažinamas tik šiais būdais:
1) sumažinant akcijų nominalias vertes;
2) anuliuojant akcijas.
4. Bendrovė, mažindama įstatinį kapitalą, pirmiausia turi anuliuoti savo akcijas. Visų akcijų nominali vertė ar akcijų skaičius visiems akcininkams mažinamas proporcingai, išskyrus šio straipsnio antrosios dalies 3 punkte (jei kitaip nenusprendžia teismas) ir 5 punkte numatytus atvejus.
5. Nutarimas sumažinti įstatinį kapitalą turi būti viešai paskelbtas 3 kartus ne trumpesniais kaip 30 dienų intervalais arba praneštas kiekvienam bendrovės akcininkui ir kreditoriui. Šios taisyklės netaikomos, kai sprendimai priimami pagal šio straipsnio 2 dalies 4 punktą, jei gautas kiekvieno kreditoriaus raštiškas sutikimas.
TAR pastaba. 5 dalies redakcija, galiojanti iki 1997-04-01.
6. Mažindama įstatinį kapitalą, bendrovė privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam savo kreditoriui.
>>> 7. Dėl įstatinio kapitalo sumažinimo bendrovės įstatų pakeitimai registruojami Įmonių rejestro įstatymo nustatyta tvarka: ne anksčiau kaip praėjus 6 mėnesiams po pirmojo ir 30 dienų po trečiojo viešo paskelbimo arba 3 mėnesiams po to, kai buvo pranešta visiems akcininkams bei kreditoriams ir buvo suteiktos papildomos garantijos jų pareikalavusiems kreditoriams. Šios taisyklės netaikomos, jei įstatinis kapitalas mažinamas anuliuojant bendrovės akcijas, kurias bendrovė supirko iš grynojo pelno ar nepaskirstytojo pelno arba įsigijo nemokamai. Įstatinis kapitalas laikomas sumažintu tik įstatų pakeitimus įregistravus Lietuvos Respublikos įmonių rejestre. Jei bendrovės įstatinis kapitalas mažinamas, kad būtų panaikinti į bendrovės balansą įrašyti nuostoliai, bendrovės įstatų pakeitimų registravimui netaikomi šioje dalyje nustatyti terminai. Įstatų pakeitimai gali būti registruojami, kai yra įvykdyti kiti šiame straipsnyje nustatyti reikalavimai.
8. Jeigu akcininkai nustatytu laiku nepristato bendrovės valdybai akcijų išimti iš apyvartos ir anuliuoti, tai bendrovės valdyba viešai paskelbia jas negaliojančiomis.
9. Bendrovė, sumažinusi savo įstatinį kapitalą, gali akcininkams grąžinti įnašus ar jų dalį arba atleisti akcininkus nuo dar neįmokėtų įnašų (dalies įnašų) už pasirašytas akcijas (padidinti jau įmokėtų įnašų vertes). Sumažinus įstatinį kapitalą, su akcininkais gali būti atsiskaitoma tik pinigais, jeigu bendrovės įstatuose ar akcijų pasirašymo sutartyje nenustatyta kita tvarka, išskyrus atvejus, kai sprendimai priimami pagal šio straipsnio 2 dalies 4 punktą.
TAR pastaba. 9 dalies redakcija, galiojanti iki 1997-04-01.

### 7842d1ac6c71
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
11 straipsnis. Bendrovės likvidavimas
1. Bendrovės likvidavimo pagrindas gali būti:
1) pasibaigęs įstatuose nurodytas bendrovės veiklos terminas;
2) teismo ar kreditorių susirinkimo sprendimas likviduoti bankrutavusią bendrovę. Šiuo atveju bendrovė likviduojama Įmonių bankroto įstatymo nustatyta tvarka;
3) teismo sprendimas likviduoti bendrovę už Lietuvos Respublikos įstatymų nustatytus teisės pažeidimus;
4) visuotinio akcininkų susirinkimo nutarimas (jeigu bendrovei nekeliama bankroto byla).
2. Institucija ar valdymo organas, šio įstatymo nustatyta tvarka nutarę likviduoti bendrovę, skiria, atšaukia ar pakeičia jos likvidatorių (likviduojamos bendrovės administratorių). Jei bendrovė likviduojama šio įstatymo nustatyta tvarka, nuo likvidatoriaus paskyrimo dienos bendrovės valdymo organai, išskyrus visuotinį akcininkų susirinkimą, netenka įgaliojimų valdyti bendrovę. Visuotinį akcininkų susirinkimą turi teisę sušaukti likvidatorius, teismas ar daugiau kaip 1/2 visų balsų turintys akcininkai šio įstatymo 21 straipsnyje nustatyta tvarka.
>>> 3. Likvidatorius Įmonių rejestro įstatymo nustatyta tvarka praneša bendrovę registravusiam rejestro tvarkytojui apie bendrovės statuso pasikeitimą ir duomenis apie likvidatorių. Bendrovei įgijus likviduojamos įmonės statusą, prieš jos pavadinimą rašomas žodis „likviduojama“.
4. Likviduojama bendrovė gali sudaryti tik tuos sandorius, kurie susiję su jos likvidavimu, taip pat kitus, kurie numatyti likvidavimo nutarime.
5. Apie bendrovės likvidavimą viešai skelbiama tris kartus su ne mažesniais kaip 2 mėnesių intervalais arba kiekvienam akcininkui ir kreditoriui pranešama raštu.
6. Bendrovės turtas gali būti dalijamas akcininkams tik praėjus 2 mėnesiams nuo tos dienos, kai trečią kartą buvo viešai paskelbta apie bendrovės likvidavimą arba pranešta visiems akcininkams ir kreditoriams.
7. Jeigu kyla ginčų dėl bendrovės skolų mokėjimo, bendrovės turtas negali būti dalijamas akcininkams, kol teismas neišspręs šio ginčo ir nebus atsiskaityta su kreditoriais. Ginčai dėl bendrovės užstatyto turto nagrinėjami Lietuvos Respublikos hipotekos įstatymo nustatyta tvarka.
8. Sumokėjus mokesčius į biudžetą, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki likviduojamos įmonės išregistravimo įstatymų nustatyta tvarka, atsiskaičius su kreditoriais ir darbuotojais, likęs likviduotos bendrovės turtas akcininkams padalijamas proporcingai jiems nuosavybės teise priklausančių akcijų nominaliai vertei. Analogiškai dalijamas ir vėliau išaiškėjęs bendrovės turtas. Jei bendrovės akcijos suteikia skirtingas teises, tai turto dalybose į tas teises turi būti atsižvelgta.
9. Priėmus sprendimą likviduoti bendrovę ir jos likvidatoriui atsiskaičius bent su vienu akcininku (paskyrus ir perdavus akcininkui likusio bendrovės turto dalį), likviduojamos bendrovės visuotinis akcininkų susirinkimas netenka teisės keisti likviduojamos įmonės statuso.

### 71e109e42af6
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Dėl Lietuvos Respublikos Vyriausybės įstatymo įgyvendinimo
Citing article, whole:
>>> Lietuvos Respublikos 1990 m. balandžio 3 d. įstatymą Nr. I-108 „Dėl pakeitimų Lietuvos Respublikos Vyriausybės įstatyme“ (

### x47734d836a7
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-04-03, register: ['1993-03-25'], number: I-108

### x6cca5d7d20c
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-10-23, register: ['1994-12-13'], number: I-693

### x0e04827e89e
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-01-09, register: ['1995-06-06'], number: I-922

### xb29b2cd3631
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-07-30, register: ['1996-11-19'], number: I-1628

---

## Lietuvos Respublikos savivaldybių infrastruktūros plėtros įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Savivaldybės infrastruktūros plėtros įmokos mokėtojai
1. Savivaldybės infrastruktūros plėtros įmoką moka teritorijoje, kurioje pagal galiojančius teritorijų planavimo dokumentus numatoma savivaldybės infrastruktūra, statomo  […]
2. Savivaldybės infrastruktūros plėtros įmoka nemokama šių statinių statybai ar rekonstravimui:
1) valstybei svarbaus projekto statinio (statinių) ir (ar) valstybei svarbiam projektui įgyvendinti skirto statinio (statinių) valstybei svarbaus projekto teritorijoje, k […]
2) geležinkelio infrastruktūros objekto (objektų), geležinkelio stočių ir joms aptarnauti skirtų statinių, susisiekimo ir inžinerinių komunikacijų aptarnavimo objekto (ob […]
3) savivaldybės infrastruktūros ir (ar) jai aptarnauti skirtų statinių;
4) statinių, skirtų krašto apsaugos sistemos institucijų funkcijoms vykdyti, krašto apsaugos tikslams skirtose teritorijose;
5) užsienio valstybių diplomatinių atstovybių ir konsulinių įstaigų, Europos Sąjungos institucijų, jų įsteigtų įstaigų, tarptautinių organizacijų ir jų atstovybių, kurios […]
3. Nuo savivaldybės infrastruktūros plėtros įmokos atleidžiami statytojai (vystytojai), kai:
1) pagal savivaldybės infrastruktūros plėtros sutartį jų lėšomis projektuojamos, statomos ir (ar) įrengiamos savivaldybės infrastruktūros išlaidos yra ne mažesnės negu ap […]
2) iki 2021 m. sausio 1 d. buvo išduotas statybą leidžiantis dokumentas ir pasikeitus esminiams statinio projekto sprendiniams reikia gauti naują statybą leidžiantį dokum […]
3) pastatas (pastatai) ir (ar) inžinerinis statinys (statiniai), statomi vietoj sugriuvusio, sunaikinto, nugriauto pastato (pastatų) ir (ar) inžinerinio statinio (statini […]
TAR pastaba. 2024-11-07 įstatymo Nr. XIV-3086 nuostatos taikomos tais atvejais, kai prašymas apskaičiuoti savivaldybės infrastruktūros plėtros įmoką pateikiamas įsigalioj […]
4. Savivaldybės taryba savo sprendimu, vadovaudamasi savo nustatyta tvarka ir savo patvirtintais kriterijais, gali nustatyti kitus, negu nurodyta šio straipsnio 2 ir 3 da […]
>>> 5. Kai, vadovaujantis teritorijų planavimo dokumentu, savivaldybės infrastruktūros plėtrai reikalingas konkretus savivaldybės infrastruktūros plėtros įmokos mokėtojui nuosavybės teise priklausantis žemės sklypas (jo dalis), šis žemės sklypas (jo dalis) gali būti įsigyjamas savivaldybės nuosavybėn Vyriausybės nustatyta tvarka. Savivaldybės infrastruktūros plėtros organizatoriaus ir savivaldybės infrastruktūros plėtros įmokos mokėtojo susitarimu atsiskaitant už savivaldybės nuosavybėn perleidžiamą savivaldybės infrastruktūros plėtros įmokos mokėtojui nuosavybės teise priklausantį žemės sklypą (jo dalį), įskaitoma, gavus savivaldybės infrastruktūros plėtros iniciatoriaus sutikimą, savivaldybės infrastruktūros plėtros įmokos mokėtojo privaloma sumokėti savivaldybės infrastruktūros plėtros įmoka (jos dalis), lygi perleidžiamo žemės sklypo (jo dalies) rinkos vertei, nustatytai atlikus individualų turto vertinimą Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka. Tokiu atveju savivaldybės infrastruktūros plėtros įmokos mokėtojo prievolė sumokėti savivaldybės infrastruktūros plėtros įmoką (jos dalį) laikoma įvykdyta. Kai perleidžiamo žemės sklypo (jo dalies) rinkos vertė, nustatyta atlikus individualų turto vertinimą Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka, yra mažesnė už mokėtiną savivaldybės infrastruktūros plėtros įmoką (jos dalį), savivaldybės infrastruktūros plėtros įmokos mokėtojas sumoka šį skirtumą.
6. Šio straipsnio 5^ dalyje nustatytas savivaldybės infrastruktūros plėtros įmokos (jos dalies) įskaitymo būdas taikomas neatsižvelgiant į tai, ar perleidžiamame žemės sk […]
7. Kai neišduodamas statybą leidžiantis dokumentas, savivaldybės infrastruktūros plėtros įmoka grąžinama savivaldybės infrastruktūros plėtros įmokos mokėtojui raštu patei […]
KETVIRTASIS SKIRSNIS
BAIGIAMOSIOS NUOSTATOS

### 4b15f532c6e1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

### 514232780dcf
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos akcinių bendrovių "Lietuvos energija", Lietuvos elektrinė ir akcinių bendrovių "Rytų skirstomieji tinklai", "Vakarų skirstomieji tinklai" a
Citing article, whole:
3 straipsnis. Sandorio sudarymo sąlygos
1. Sudarius šį sandorį, įvertinus valstybei nuosavybės teise priklausančių akcijų dalies sumažėjimo riziką, valstybei nuosavybės teise turi priklausyti akcinių bendrovių „Rytų skirstomieji tinklai“ ir „Vakarų skirstomieji tinklai“ akcijų paketai, suteikiantys daugiau kaip po 2/3 balsų kiekvienos iš šių bendrovių visuotiniame akcininkų susirinkime.
>>> 2. Valstybei priklausančios akcinių bendrovių „Rytų skirstomieji tinklai“ ir „Vakarų skirstomieji tinklai“ akcijos perduodamos mainais už Vokietijos bendrovei E.ON Energie AG nuosavybės teise priklausančias akcinių bendrovių „Lietuvos energija“ ir Lietuvos elektrinė akcijas keitimo santykiu, nustatytu derybų metu atsižvelgiant į nurodytų bendrovių akcijų vertę. Šią vertę nustato nepriklausomas turto vertintojas pagal Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymą.
3. Vyriausybei suteikiama teisė sudaryti šio Įstatymo 2 straipsnyje nurodytą mainų sutartį tik su sąlyga, kad Vokietijos bendrovė E.ON Energie AG prisiims šiuos įsipareigojimus:
1) tuo atveju, jeigu tretieji asmenys privatizavimo metu įsigis akcinių bendrovių „Rytų skirstomieji tinklai“ ir „Vakarų skirstomieji tinklai“ akcijas, parduoti jai nuosavybės teise priklausančias, įskaitant po mainų sutarties įvykdymo įgytas, šių bendrovių akcijas tretiesiems asmenims, kurie įsigis akcinių bendrovių „Rytų skirstomieji tinklai“ ir „Vakarų skirstomieji tinklai“ akcijas privatizavimo metu, trečiųjų asmenų oficialaus pasiūlymo sąlygomis, jei jie to pareikalautų;
2) neparduoti ar kitaip neperleisti, neįkeisti jai nuosavybės teise priklausančių, įskaitant po mainų sutarties įvykdymo įgytų, akcinių bendrovių „Rytų skirstomieji tinklai“ ir „Vakarų skirstomieji tinklai“ akcijų iki šios dalies 1 punkte nurodyto oficialaus pasiūlymo galiojimo pabaigos.
4. Sprendimą dėl šio Įstatymo 2 straipsnyje nurodytos akcijų mainų sutarties sudarymo priima ir sutartį su Vokietijos bendrove E.ON Energie AG pasirašo Vyriausybė.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
______________

### a8f4e3a96803
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos sveikatos priežiūros biudžetinių įstaigų reorganizavimo į valstybės ir savivaldybių sveikatos priežiūros viešąsias įstaigas įstatymas
Citing article, whole:
4 straipsnis. BĮ pertvarkymo į VĮ tvarka
1. BĮ, išskyrus tas, kurios pagal Sveikatos priežiūros įstaigų įstatymą lieka biudžetinės, reorganizuojamos į VĮ pagal Sveikatos priežiūros įstaigų įstatyme numatytą nomenklatūrą ir pavaldumą. Šis reorganizavimas turi būti baigtas iki 1997 m. spalio 1 d. ir atliekamas šia tvarka:
1) BĮ steigėjas priima sprendimą pertvarkyti BĮ į VĮ ir patvirtina VĮ įstatus;
2) BĮ steigėjas nustato BĮ prievoles, perduodamas atitinkamai VĮ, ir jų perdavimo tvarką;
3) BĮ inventorizuoja savo turtą ir inventorizavimo duomenis perduoda VĮ steigėjui;
4) VĮ steigėjas su VĮ sudaro panaudos sutartį;
5) VĮ įregistruojama įstatymų nustatyta tvarka.
>>> 2. BĮ pertvarkymo laikotarpiu BĮ vadovų ir darbuotojų darbo santykiai tęsiasi atitinkamoje VĮ pagal Darbo sutarties įstatymo [[32 straipsnio]] reikalavimus, išskyrus jų darbo apmokėjimo sąlygas, kurios gali būti keičiamos Darbo sutarties įstatymo [[22 straipsnio]] nustatyta tvarka.

### f47ce6b9c384
Tool says: a law that is no longer in force is cited.
Details: „22 straipsnio“ → Lietuvos Respublikos darbo sutarties įstatymas darbo sutarties įstatymo
Reference: „22 straipsnio“ at 4 str. 2 d.
Register: the cited law is not in force since 2003-01-01.

### 0fc3cbac840b
Tool says: a law that is no longer in force is cited.
Details: „32 straipsnio“ → Lietuvos Respublikos darbo sutarties įstatymas darbo sutarties įstatymo
Reference: „32 straipsnio“ at 4 str. 2 d.
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
8 straipsnis. Valstybės valdžios, valdymo ir kontrolės institucijų pareigos užtikrinant piliečių, suinteresuotos visuomenės, kitų juridinių ir fizinių asmenų teises
¶1 Valstybės valdžios, valdymo ir kontrolės institucijos pagal savo kompetenciją privalo :
1) stebėti aplinkos kokybės pokyčius ir informuoti apie tai visuomenę, nustatyti ekologiškai pagrįstus ir techniniu požiūriu įgyvendinamus aplinkos kokybės normatyvus bei standartus;
2) tenkinti arba motyvuotai atmesti piliečių, suinteresuotos visuomenės, kitų juridinių ir fizinių asmenų pasiūlymus aplinkos apsaugos klausimais;
3) Neteko galios nuo 2024-05-01
4) neleisti, kad ūkinės veiklos subjektai pažeistų aplinkos apsaugos įstatymus, normatyvus ir standartus;
5) kai planuojamai ūkinei veiklai atliekama atranka dėl poveikio aplinkai vertinimo vadovaujantis Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymo nuostatomis, įvertinti ir atsižvelgti į suinteresuotos visuomenės pasiūlymus atlikti planuojamos ūkinės veiklos poveikio aplinkai vertinimą;
6) įvertinti ir atsižvelgti į suinteresuotos visuomenės pasiūlymus dėl atliekamo planuojamos ūkinės veiklos poveikio aplinkai vertinimo ir galimo planuojamos ūkinės veiklos poveikio aplinkai;
7) užtikrinti, kad būtų atlyginta padaryta žala ar neigiamas poveikis aplinkai, o neteisėta veikla padarę žalą aplinkai kalti asmenys – nubausti;
8) organizuoti aplinkosauginį švietimą ir mokymą, nustatyta tvarka teikti informaciją apie aplinką;
9) skatinti piliečius, suinteresuotą visuomenę, kitus juridinius ir fizinius asmenis dalyvauti priimant ir įgyvendinant sprendimus aplinkos apsaugos srityje;
10) nustatyta tvarka reikalauti, kad atsakingi asmenys imtųsi prevencinių, aplinkos atkūrimo ar kitų aplinkos apsaugos priemonių, taip pat kontroliuotų, kaip vykdomos šios priemonės.
>>> ¶2 Savivaldybės administracijos direktoriaus įgalioti savivaldybės administracijos valstybės tarnautojai, vykdydami aplinkos apsaugos kontrolę, turi teisę pateikę tarnybinį pažymėjimą patekti (įeiti, įvažiuoti) į privačias teritorijas ir jose esančius objektus (statinius, įrenginius, patalpas ir kt.), išskyrus tikrinamo fizinio asmens gyvenamąsias patalpas. Savivaldybės administracijos direktoriaus įgalioti savivaldybės administracijos valstybės tarnautojai, pateikę teismo nutartį, turi teisę patekti į tikrinamo fizinio asmens gyvenamąsias patalpas (tarp jų ir nuomojamas ar naudojamas kitu pagrindu). Teismo nutartis gaunama mutatis mutandis vadovaujantis Lietuvos Respublikos aplinkos apsaugos valstybinės kontrolės įstatymo [[12^1 straipsniu]]. Jeigu pradėjus administracinio nusižengimo teiseną nustatoma, kad padaryta veika turi administracinio nusižengimo, kurį tirti savivaldybės administracijos valstybės tarnautojams įstatymu įgaliojimai nesuteikti, požymių, surinkta medžiaga perduodama institucijai, kuri pagal įstatymą turi įgaliojimus vykdyti administracinio nusižengimo tyrimą ir dėl jo surašyti administracinio nusižengimo protokolą.

Cited law (Lietuvos Respublikos aplinkos apsaugos valstybinės kontrolės įstatymas): there is no heading „12^1 straipsnis“ in the law today.
Straipsnio „12^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 11, 12, 13 (iš viso antraščių: 46).

### 51b17c24c33f
Tool says: the cited place does not exist in the other law.
Details: „12^1 straipsniu“ → Lietuvos Respublikos aplinkos apsaugos valstybinės kontrolės įstatymas 12^1
Reference: „12^1 straipsniu“ at 8 str. 2 d.

---

## Lietuvos Respublikos gyventojų registro įstatymas
Citing article, whole:
7 straipsnis. Gyventojų registro valdytojo ir tvarkytojo (tvarkytojų) teisės ir pareigos
1. Gyventojų registro valdytojas turi Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatymo (toliau – Valstybės informacinių išteklių valdymo įstatymas) 24 straipsnio 1 ir 2 dalyse nustatytas teises ir to paties straipsnio 3 ir 4 dalyse nustatytas pareigas.
>>> 2. Gyventojų registro tvarkytojas (tvarkytojai) turi Valstybės informacinių išteklių valdymo įstatymo [[24 straipsnio 5 dalyje]] nustatytas teises ir to paties straipsnio 6 dalyje nustatytas pareigas.
3. Gyventojų registro valdytojas ir tvarkytojas (tvarkytojai), be šiame straipsnyje nurodytų teisių ir pareigų, taip pat turi teises ir pareigas, nustatytas Gyventojų registro nuostatuose.

Cited law (Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatymas), 24 straipsnis today:
24 straipsnis. Informacinių sistemų atnaujinimas, pertvarkymas ar likvidavimas
1. Informacinė sistema atnaujinama:
1) kai pasikeičia subjektui teisės aktuose nustatytos funkcijos, kurioms atlikti reikalingi duomenys tvarkomi šioje informacinėje sistemoje;
2) kai informacinės sistemos naudojimo metu atsiranda papildomų duomenų tvarkymo poreikių, kurie iš esmės keičia įdiegtus duomenų tvarkymo procesus;
3) sukūrus naujų technologinių sprendinių, kurie iš esmės keičia naudotas IT priemones;
4) kai naudojamos IT priemonės nustoja būti palaikomos informacinių technologijų tiekėjų;
5) kai turimomis priemonėmis negalima užtikrinti saugaus duomenų tvarkymo informacinėje sistemoje;
6) pasikeitus IT architektūros formavimo strateginėms kryptims ir IT architektūros reikalavimams, valstybės informacinių išteklių svarbai ar kitiems reikalavimams;
7) pasikeitus asmenų, kurie naudojasi informacine sistema, poreikiams.
2. Informacinė sistema pertvarkoma:
1) sujungiant ar išskaidant informacines sistemas;
2) keičiant duomenų ir (ar) informacinės sistemos valdytoją ar tvarkytoją;
3) pasikeitus registro informacinės sistemos objektui;
4) nelikus registro informacinės sistemos objekto ar objektų – pertvarkant registro informacinę sistemą į valstybės informacinę sistemą arba vidaus administravimo informacinę sistemą;
5) atsiradus poreikiui registruoti registro informacinės sistemos objektą ar objektus – pertvarkant valstybės informacinę sistemą arba vidaus administravimo informacinę sistemą į registro informacinę sistemą;
6) siaurinant ar plečiant informacinės sistemos funkcionalumus ir joje tvarkomų duomenų apimtį – pertvarkant valstybės informacinę sistemą į vidaus administravimo informacinę sistemą arba vidaus administravimo informacinę sistemą į valstybės informacinę sistemą.
3. Informacinė sistema likviduojama, jeigu:
1) nelieka poreikio tvarkyti registrą ar duomenų, kurie tvarkomi šioje informacinėje sistemoje;
2) panaikinamos teisės aktų nustatytos funkcijos, kurioms atlikti buvo įsteigta informacinė sistema;
3) nelieka poreikio užtikrinti sąveiką ir keitimąsi duomenimis su kitų Europos Sąjungos valstybių narių ar Europos ekonominės erdvės valstybių informacinėmis sistemomis;
4) informacinės sistemos netikslinga atnaujinti arba pertvarkyti dėl pasenusios ir nebepalaikomos programinės įrangos, užtikrinančios jos veikimą.
4. Informacinė sistema atnaujinama, pertvarkoma ar likviduojama Vyriausybės nustatyta valstybės informacinių išteklių valdymo ir tvarkymo tvarka.

### bf6b54709773
Tool says: the cited place does not exist in the other law.
Details: „24 straipsnio 5 dalyje“ → Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatymas 24 str. 5 d.
Reference: „24 straipsnio 5 dalyje“ at 7 str. 2 d.

---

## Lietuvos Respublikos akcinės bendrovės "Mažeikių nafta" akcijų įsigijimo ir disponavimo jomis įstatymas
Citing article, whole:
3 straipsnis. Disponavimas akcinės bendrovės „Mažeikių nafta“ akcijomis
1. Šio įstatymo 2 straipsnio 1 dalyje nurodytos akcijos, jeigu jas nuosavybės teise įsigyja valstybė, ir kitos valstybei nuosavybės teise priklausančios akcinės bendrovės „Mažeikių nafta“ akcijos Lietuvos Respublikos Vyriausybės sprendimu gali būti parduodamos netaikant Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymo (Žin., 1997, Nr. 107-2688). Atsižvelgdama į šio įstatymo 1 straipsnyje nustatytus tikslus, akcijų pirkėją (pirkėjus) bei pardavimo būdą derybų su vienu ar keliais pretendentais būdu parenka, pardavimo kainą ir kitas sandorio sąlygas nustato bei akcijų perleidimo sutartį, gavusi Seimo pritarimą esminėms sutarties nuostatoms, valstybės vardu sudaro Lietuvos Respublikos Vyriausybė arba jos įgaliota institucija. Valstybės pajamos, gautos pardavus akcinės bendrovės „Mažeikių nafta“ akcijas, naudojamos pasiskolintoms lėšoms grąžinti ir su jomis susijusioms išlaidoms dengti, o viršijančios pasiskolintų lėšų sumą bei išlaidas, susijusias su skolinimusi, pervedamos į Privatizavimo fondo sąskaitą.
2. (Neteko galios nuo 2008 m. gruodžio 30 d.)
>>> 3. Šio įstatymo 2 straipsnio 1 ir 2 dalyse bei 3 straipsnio 1 dalyje nurodytų akcijų perleidimo sandorių dalyviams, kai jie įgyvendina šiuos sandorius, Lietuvos Respublikos vertybinių popierių rinkos įstatymo (Žin.,1996, Nr. 16-412; 2001, Nr. 112-4074) reikalavimai pateikti privalomą oficialų pasiūlymą bei vertybinių popierių pirkimo–pardavimo sandorius sudaryti vertybinių popierių biržoje netaikomi.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_______________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
AKCINĖS BENDROVĖS „MAŽEIKIŲ NAFTA“ AKCIJŲ ĮSIGIJIMO IR DISPONAVIMO JOMIS ĮSTATYMO 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Redagavo Aušra Bodin (2008-12-30)
[email protected]

### b52a4f3f93ae
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2007-02-08: Lietuvos Respublikos vertybinių popierių rinkos įstatymas
Register: the cited law is not in force since 2007-02-08.

---

## Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinasis įstatymas
Citing article, long: the part in question whole, the rest shortened:
23 straipsnis. Įstatymo įsigaliojimas ir įgyvendinimas
1. Šis įstatymas įsigalioja nuo 1997 m. rugsėjo 1 d.
2. Pagal šį įstatymą žala atlyginama ir tiems asmenims, kurių sveikata dėl nelaimingo atsitikimo darbe buvo sužalota, kurie dėl šios priežasties neteko maitintojo (šio įs […]
3. Neteko galios nuo 2010 m. balandžio 27 d.
4. Asmenims, kurių teisė į žalos atlyginimą atsirado iki šio įstatymo įsigaliojimo, žalos atlyginimo mokėjimas anksčiau galiojusia tvarka nutraukiamas nuo 1997 m. rugsėjo […]
5. Jeigu asmenims, pagal šį įstatymą turintiems teisę gauti netekto darbingumo periodinę kompensaciją, ji būtų mažesnė negu iki šio įstatymo įsigaliojimo mokėtas žalos at […]
6. Vyriausybė iki 1997 m. rugsėjo 1 d.:
1) (neteko galios nuo 2010 m. balandžio 27 d.);
2) patvirtina Žalos atlyginimo nukentėjusiesiems dėl sveikatos sužalojimo darbe ar susirgimo profesine liga, kai ši prievolė pereina valstybei, tvarką.
7. Šis įstatymas taikomas žalai atlyginti:
1) dėl nelaimingų atsitikimų darbe, įvykusių iki 1999 m. gruodžio 31 d. įskaitytinai, ir susirgimų profesine liga, kurie nustatyta tvarka buvo pripažinti profesinėmis lig […]
2) dėl susirgimų profesine liga, nustatyta tvarka pripažintų profesinėmis ligomis po 2000 m. sausio 1 d., bet ne vėliau kaip iki 2023 m. gruodžio 31 d. įskaitytinai, tiem […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 2, 4, 8, 11, 12, 13, 18, 20 STRAIPSNIŲ PAKEITIMO IR P […]
Asmenims, kurių teisė į žalos atlyginimą atsirado iki šio įstatymo įsigaliojimo, šio įstatymo nustatyta tvarka, bet ne vėliau kaip per 6 mėnesius nuo šio įstatymo įsigali […]
>>> 1) gaunantiems periodinę netekto darbingumo kompensaciją - ne vėliau kaip iki 2000 m. birželio 31 d.;
2) gavusiems ar gaunantiems vienkartinę netekto darbingumo kompensaciją - ne vėliau kaip iki 2000 m. rugsėjo 30 d.
Jeigu perskaičiuotas pagal šį įstatymą žalos atlyginimo dydis yra mažesnis negu buvo iki 1999 m. gruodžio 1 d., mokamas buvusio iki šio įstatymo įsigaliojimo dydžio žalos […]
2.
Lietuvos Respublikos Seimas, Įstatymas
ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 18(1) STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 2, 12, 18(1), 20, 23 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio Įstatymo 3 straipsnis įsigalioja nuo 2003 m. sausio 1 d.
4.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, LIGOS IR MOTINYSTĖS SOCIALINIO DRAUDIMO ĮSTATYMO, NELAIMINGŲ ATSITIKIMŲ DARBE  […]
Šis Įstatymas įsigalioja nuo 2003 m. sausio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 18(1) STRAIPSNIO PAPILDYMO ĮSTATYMAS
Šio Įstatymo 1 straipsnyje išdėstytame 18^(1) straipsnio 1 dalies 4 punkte nurodytiems asmenims mokamas tokio dydžio žalos atlyginimas, į kokį jie turėjo teisę 2003 m. sa […]
Šio Įstatymo nuostatos taikomos nuo 2003 m. sausio 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
NELAIMINGŲ ATSITIKIMŲ DARBE IR PROFESINIŲ LIGŲ SOCIALINIO DRAUDIMO ĮSTATYMO IR ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTA […]
Šis Įstatymas taikomas nuo 2000 m. sausio 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
NELAIMINGŲ ATSITIKIMŲ DARBE IR PROFESINIŲ LIGŲ SOCIALINIO DRAUDIMO ĮSTATYMO, ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATY […]
Šis Įstatymas įsigalioja nuo 2005 m. sausio 1 d.
8.
Lietuvos Respublikos Seimas, Įstatymas
LIGOS IR MOTINYSTĖS SOCIALINIO DRAUDIMO ĮSTATYMO, NELAIMINGŲ ATSITIKIMŲ DARBE IR PROFESINIŲ LIGŲ SOCIALINIO DRAUDIMO ĮSTATYMO, ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ  […]
Šis Įstatymas įsigalioja nuo 2005 m. liepos 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 2, 7, 9, 11, 14, 18, 19, 23 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI 8 STRAIP […]
10.
Lietuvos Respublikos Seimas, Įstatymas
ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 19 STRAIPSNIO PAKEITIMO ĮSTATYMAS
11.
Lietuvos Respublikos Seimas, Įstatymas
ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATYMO 7 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja po vieno mėnesio nuo paskelbimo leidinyje „Valstybės žinios“ dienos, t. y. nuo 2011-12-30.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinojo įstatymo Nr. VIII-366 20 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinojo įstatymo Nr. VIII-366 2, 3, 7, 11, 12, 13 straipsnių ir antroj […]
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinojo įstatymo Nr. VIII-366 12 ir 13 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinojo įstatymo Nr. VIII-366 18 ir 18-1 straipsnių pakeitimo įstatyma […]
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinojo įstatymo Nr. VIII-366 22 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žalos atlyginimo dėl nelaimingų atsitikimų darbe ar susirgimų profesine liga laikinojo įstatymo Nr. VIII-366 1, 2, 7, 12, 13, 14, 15, 16, 17, 18-1, 1 […]

### x48e997de504
Tool says: impossible date.
Details: pasikartojantis žodis ar neįmanoma data | date_text: 2000 m. birželio 31 d.

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 7, 9, 16, 17, 20, 43, 44, 46, 51, 69, 71, 72^1, 75^1 STRAIPSNIŲ IR VIENUOLIKTOJO SKIRSNIO PA
Citing article, whole:
7 straipsnis. 43 straipsnio pakeitimas
1. Pakeisti 43 straipsnio 2 dalies 1 punktą ir jį išdėstyti taip:
>>> „1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie sutarties su visuomeniniu tiekėju nutraukimą, jų pareigą pasirinkti nepriklausomą tiekėją iki šio straipsnio 1 dalies 2 ar 3 punkte nurodytos datos, numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą vartotojams per nustatytą terminą nepasirinkus nepriklausomo tiekėjo, įskaitant informaciją apie garantinį elektros energijos tiekėją, garantinio tiekimo pradžią ir garantinio tiekimo sąlygas, numatytas šio straipsnio 14 dalyje ir šio įstatymo 44 straipsnyje, naujų sutarčių sudarymą ir ankstesnių sutarčių pasibaigimą, taip pat apie tai, kad skirstomųjų tinklų operatorius perduos jų asmens duomenis nepriklausomiems tiekėjams pasiūlymų dėl elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikimo tikslu, nurodant, kokiais terminais ir kokie asmens duomenys bus perduoti to pageidaujantiems nepriklausomiems tiekėjams, ir apie tai, kad šie vartotojai turi teisę pranešti skirstomųjų tinklų operatoriui apie savo nesutikimą dėl jų asmens duomenų perdavimo nepriklausomiems tiekėjams;“.
2. Pakeisti 43 straipsnio 10 dalį ir ją išdėstyti taip:
„10. Nepriklausomi tiekėjai, pasibaigus šio straipsnio 9 dalyje nurodytam terminui, vartotojų, kurie per šio straipsnio 1 dalies 1, 2 ir 3 punktuose nurodytą terminą nepasirinko nepriklausomo tiekėjo ir kuriems dėl to užtikrinamas garantinis tiekimas, kas mėnesį skirstomųjų tinklų operatoriaus atnaujinamus duomenis tvarko tiek, kiek to reikia pasiūlymams dėl elektros energijos pirkimo–pardavimo sutarties arba elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikti, tačiau ne ilgiau kaip iki 2026 m. gruodžio 31 d.“
3. Papildyti 43 straipsnį 10^1 dalimi:
„10^1. Buitinių vartotojų, kuriems garantinis tiekimas užtikrinamas dėl to, kad jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekti elektros energiją sutartomis su buitiniais vartotojais sąlygomis, nutraukia veiklą arba elektros energijos pirkimo–pardavimo sutartį, arba elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartį, duomenys nepriklausomiems tiekėjams teikiami šio įstatymo 44 straipsnio 7 dalyje nustatyta tvarka.“

### x246f9789115
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-08-01 ankstesnis už priėmimo datą 2022-12-13 | limit: 2021-08-01, adopted: 2022-12-13

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
64 straipsnis. Apeliacinė komisija
1. Šio įstatymo 6^1 straipsnio 27 dalyje, 9 straipsnio 14 dalyje ir 51 straipsnio 3 dalyje nurodytos Apeliacinės komisijos personalinę sudėtį tvirtina ir asmenų skundų nagrinėjimo tvarką nustato Lietuvos Respublikos Vyriausybės įgaliota institucija.
>>> 2. Apeliacinė komisija sudaroma iš profesinių kvalifikacijų pripažinimo koordinatoriaus, Lietuvos Respublikos kompetentingų institucijų ir Studijų kokybės vertinimo centro atstovų – iš viso ne mažiau kaip iš 11 narių.
3. Apeliacinė komisija atlieka šias funkcijas:
1) nagrinėja asmenų skundus dėl Lietuvos Respublikos kompetentingų institucijų priimtų sprendimų, susijusių su kitoje valstybėje narėje ar trečiojoje valstybėje įgytos profesinės kvalifikacijos pripažinimu, ir dėl šio įstatymo 9 straipsnio 9 dalies 2 punkte nurodytų sprendimų;
2) pagal kompetenciją teikia informaciją apie savo priimtus sprendimus.
4. Lietuvos Respublikos kompetentingos institucijos sprendimą dėl asmens profesinės kvalifikacijos pripažinimo, priimtą išnagrinėjus asmens prašymą pripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytą profesinę kvalifikaciją, Apeliacinei komisijai gali skųsti asmuo, nesutinkantis su Lietuvos Respublikos kompetentingos institucijos sprendimu nepripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytos profesinės kvalifikacijos. Tais atvejais, kai Lietuvos Respublikos kompetentinga institucija nustatytu laiku sprendimo dėl asmens prašymo pripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytą profesinę kvalifikaciją nepriima, asmuo dėl pažeistos teisės gali pateikti skundą Apeliacinei komisijai.
5. Asmuo, nesutinkantis su šio įstatymo 9 straipsnio 9 dalies 2 punkte nurodytu Lietuvos Respublikos kompetentingos institucijos sprendimu, priimtu išnagrinėjus deklaraciją dėl leidimo laikinai ir kartais teikti paslaugas Lietuvos Respublikoje, gali jį skųsti Apeliacinei komisijai.
6. Šio straipsnio 4 ir 5 dalyse nurodyti skundai paduodami per 14 darbo dienų nuo skundžiamo sprendimo priėmimo arba termino išnagrinėti asmens prašymą pripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytą profesinę kvalifikaciją pabaigos dienos.
7. Apeliacinei komisijai pateiktas skundas turi būti išnagrinėtas ir sprendimas dėl jo priimtas per vieną mėnesį nuo skundo gavimo dienos.
8. Apeliacinė komisija motyvuotu sprendimu atsisako nagrinėti asmens skundą, jeigu:
1) praleistas skundo padavimo terminas ir asmuo neprašo jo atnaujinti;
2) jau buvo priimtas vienas iš šio straipsnio 9 dalyje nurodytų sprendimų dėl to paties asmens, dėl to paties dalyko ir tuo pačiu pagrindu.
9. Apeliacinė komisija, išnagrinėjusi skundą, priima vieną iš šių motyvuotų sprendimų:
1) palikti galioti Lietuvos Respublikos kompetentingos institucijos priimtą sprendimą dėl profesinės kvalifikacijos pripažinimo, kai kitoje valstybėje narėje ar trečiojoje valstybėje įgyta profesinė kvalifikacija, ar šio įstatymo 9 straipsnio 9 dalies 2 punkte nurodytą sprendimą ir asmens skundą atmesti;
2) įpareigoti Lietuvos Respublikos kompetentingą instituciją atlikti pakartotinį kitoje valstybėje narėje ar trečiojoje valstybėje įgytos profesinės kvalifikacijos vertinimą;
3) įpareigoti Lietuvos Respublikos kompetentingą instituciją atlikti pakartotinį profesinės kvalifikacijos vertinimą, kai paslaugos teikiamos laikinai ir kartais.
10. Asmuo, nesutinkantis su Apeliacinės komisijos sprendimu, gali jį skųsti administraciniam teismui Administracinių bylų teisenos įstatymo nustatyta tvarka.

### 797d1d9d7308
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.

---

## Lietuvos Respublikos azartinių lošimų įstatymas
Citing article, long: the part in question whole, the rest shortened:
10 straipsnis. Lošimų organizavimo draudimai ir apribojimai
1. Draudžiama organizuoti lošimus, nenurodytus šiame įstatyme arba pažeidžiant šio įstatymo nustatytą tvarką.
2. Draudžiama organizuoti lošimus šiose vietose:
1) gyvenamuosiuose namuose, išskyrus tuos, kurių pirmuosiuose aukštuose esančios negyvenamosios patalpos pagal namo projektą ir eksploataciją yra pritaikytos kitai veikla […]
2) ikimokyklinio ugdymo mokyklose;
3) bendrojo ugdymo mokyklose;
4) profesinio mokymo įstaigose;
5) aukštosiose mokyklose;
6) neformaliojo vaikų švietimo mokyklose ir formalųjį švietimą papildančio ugdymo mokyklose;
7) neformaliojo suaugusiųjų švietimo mokyklose;
8) sveikatos priežiūros įstaigose;
9) vaikų sanatorijose;
10) kultūros įstaigose;
11) bibliotekose;
12) teatruose;
13) muziejuose ir parodų salėse;
14) kredito įstaigose ir kitose finansų institucijose;
15) parduotuvėse, išskyrus lažybų ir totalizatoriaus punktų steigimą prekybos centruose, kurie pagal savo paskirtį yra pritaikyti ne vien parduotuvių veiklai ir kuriuose  […]
16) valstybės ir savivaldybių institucijose bei įstaigose;
17) kino teatruose, geležinkelio ir autobusų stotyse, oro uostuose, jūrų uostuose;
18) pašto įstaigose.
3. Draudžiama lošti savo bendrovės organizuojamuose lošimuose asmenims (patiems, per kitą asmenį arba pagal kito asmens išduotą įgaliojimą) – lošimus organizuojančios ben […]
4. Lošimus organizuojančiai bendrovei draudžiama užtikrinti kitų subjektų bet kokių prievolių įvykdymą ir teikti kitiems asmenims bet kokias paskolas.
5. Draudžiama atsiskaityti banko (debeto, kredito) kortelėmis ir statyti bankomatus patalpose, kuriose organizuojami lošimai. Ši nuostata netaikoma vietoms, kuriose organ […]
6. Patalpose, kuriose organizuojami lošimai B kategorijos automatais, bingas, lošimai A kategorijos automatais ir stalo lošimai, lažybos, totalizatorius, draudžiama kita  […]
7. Neteko galios nuo 2025-11-01
7^1. Draudžiama eksploatuoti į elektroninę automatų duomenų valdymo sistemą nesujungtus automatus.
8. Draudžiama naudoti lošimo ir nuotolinio lošimo įrenginius kitais ne su azartinių lošimų organizavimu susijusiais tikslais, išskyrus personalo rengimą darbui su lošimo  […]
9. Lietuvos Respublikos teritorijoje draudžiama lošimų reklama (toliau – reklama), išskyrus:
1) lošimus organizuojančios bendrovės pavadinimo ir (ar) prekių ženklo skelbimą ant lošimų organizatoriaus buveinės pastato ar pastato, kuriame yra lošimų organizavimo vi […]
2) lošimus organizuojančios bendrovės pavadinimo ir (ar) prekių ženklo, informacijos apie lošimus organizuojančios bendrovės organizuojamų lošimų rūšių skelbimą lošimų or […]
3) informacijos apie lošimus skelbimą leidiniuose (informaciniuose pranešimuose), kurie skirti tik lošimų verslo subjektams;
4) lažybas organizuojančios bendrovės pavadinimo ir (ar) prekių ženklo, šalia nurodant žodį „lažybos“, skelbimą (toliau – lažybų reklama), jeigu atitinka šias sąlygas:
a) televizijoje, radijuje ir internete leistina lažybų reklama galima transliuojant ne ilgesnės kaip 15 sekundžių trukmės reklaminius intarpus ne daugiau kaip tris kartus […]
b) interneto svetainėse skelbiama lažybų reklama negali būti pateikiama iškylančiuosiuose languose (tai yra reklama, kuri uždengia visą ar dalį svetainės turinio, langai, […]
TAR pastaba. 10 straipsnio 9 dalies 4 punkto redakcija nuo 2028-01-01:
4) netenka galios 2028-01-01.
9^1. Skelbiant šio straipsnio 9 dalyje nurodytą reklamą draudžiama nurodyti bet kokią papildomą rašytinę, vaizdinę ar garsinę informaciją.
9^2. Skelbiant šio straipsnio 9 dalyje nurodytą reklamą turi būti pateikti šio įstatymo 10^4 straipsnio 2 punkte nurodyti informaciniai pranešimai. Informacinių pranešimų […]
9^3. Draudžiama skleisti informaciją apie lošimus organizuojančios bendrovės bet kokio pobūdžio viešų renginių, veiklų, fizinių ir juridinių asmenų rėmimą, išskyrus rėmim […]
1) rėmėjo pristatyme gali būti nurodomas tik rėmėjo pavadinimas ir (ar) prekių ženklas, remiamo asmens pavadinimas, vardas ir (ar) pavardė;
2) rėmėjo pristatymai renginių organizavimo vietoje gali būti skelbiami prieš remiamus renginius, kuriuose dalyvauja ar kuriuos organizuoja remiamas asmuo, renginių metu, […]
3) rėmėjo pristatymai skelbimuose apie remiamus renginius ar jų transliacijas gali būti pateikiami tik tuo atveju, jeigu skelbimuose nurodomi būsimo remiamo renginio ar j […]
4) informacija apie šioje dalyje nurodytus remiamus renginius ar jų transliacijas gali būti skelbiama programose ir šios programos, retransliuojamos ir kitaip viešai skel […]
5) rėmėjo pristatymai renginių organizavimo vietoje skelbiami tik ant reklaminių stendų, dangos, remiamų asmenų aprangos ar kitose panašaus pobūdžio vietose.
TAR pastaba. 10 straipsnio 9^3 dalies redakcija nuo 2028-01-01:
9^3. Draudžiama skleisti informaciją apie lošimus organizuojančios bendrovės bet kokio pobūdžio viešų renginių, veiklų, fizinių ir juridinių asmenų rėmimą.
9^4. Šio straipsnio 9^3 dalyje nustatyti informavimo apie rėmimą apribojimai netaikomi rėmėjo pristatymams ant remiamų asmenų aprangos, kurią dėvi ir (ar) savo reikmėms n […]
10. Draudžiama į lošimo namus (kazino), lošimo automatų ir bingo salonus, lažybų ir totalizatorių punktus įleisti jaunesnius kaip 21 metų asmenis, taip pat asmenis, nepat […]
10^1. Lošimų organizatorius, nustatęs, kad jis teikia paslaugas asmeniui, kuriam draudžiama lošti, arba kad tam asmeniui draudžiama būti lošimo vietoje, privalo nedelsdam […]
11. Lošimus organizuojančios bendrovės visos akcijos turi būti vardinės.
12. Neteko galios nuo 2020-07-01.
13. Lošimus organizuojančiai bendrovei draudžiama gaminti, taip pat rinkti iš dalių lošimo įrenginius, juos remontuoti, kurti naujas ar keisti esamas lošimo algoritmo pro […]
14. Lošimus organizuojančiai bendrovei draudžiama būti kitų įmonių steigėja ir akcininke.
15. Licencija organizuoti lošimus negali būti parduota arba kitu būdu perleista kitoms bendrovėms.
16. Gali būti taikomi ir kiti lošimų organizavimo draudimai bei apribojimai, nustatyti šiame ir kituose Lietuvos Respublikos įstatymuose.
17. Draudžiama B kategorijos automatus jungti į „kaupiamojo fondo“ sistemą.
18. Šio straipsnio 4, 11 ir 14 dalių apribojimai taikomi ir bendrovėms, pateikusioms prašymą išduoti licenciją organizuoti azartinius lošimus.
19. Lietuvos Respublikoje draudžiama skatinti dalyvauti lošimuose – bet kuria forma ir bet kokiomis priemonėmis skleisti informaciją ar atlikti įtikinėjimo veiksmus, skatinančius dalyvauti lošimuose ar nuotoliniuose lošimuose. Skatinimu dalyvauti lošimuose nėra laikoma:
1) reklamos, atitinkančios šio straipsnio 9, 9^1 ir 9^2 dalyse nustatytus reikalavimus, skelbimas;
2) informacijos apie rėmimą, atitinkančios šio straipsnio 9^3 dalyje nustatytus reikalavimus, skelbimas;
TAR pastaba. 10 straipsnio 19 dalies 2 punkto redakcija nuo 2028-01-01:
2) netenka galios 2028-01-01.
>>> 3) lošimų organizavimo reglamento, organizuojamų nuotolinių lošimų pasiūlos be papildomos rašytinės, vaizdinės ar garsinės informacijos skelbimas, šio straipsnio 20 dalyje, šio įstatymo 20^1 straipsnio 3 dalyje, 20^3 straipsnio 2, 4, 5 dalyse, [[20^6 straipsnyje]] nurodytos informacijos skelbimas, kai ši informacija pateikiama interneto svetainėse, kuriose organizuojami nuotoliniai lošimai;
4) lošimų organizavimo reglamento, šio įstatymo 19 straipsnio 2 dalyje nurodytos informacijos skelbimas ir organizuojamų lažybų pasiūlos be papildomos rašytinės, vaizdinės ar garsinės informacijos skelbimas lošimų organizavimo vietose.
20. Kiekvienas asmuo turi teisę Priežiūros tarnybai arba lošimų organizatoriui pateikti prašymą neleisti jam lošti ir dalyvauti nuotoliniuose lošimuose (toliau – prašymas […]
21. Asmenis, pateikusius prašymus neleisti lošti, draudžiama įleisti į lošimų organizavimo vietas ir leisti jiems dalyvauti nuotoliniuose lošimuose jų prašyme neleisti lo […]

Cited law (Lietuvos Respublikos azartinių lošimų įstatymas), 20^6 straipsnis today:
20^6 straipsnis. Neteko galios nuo 2025-11-01
¶1 Straipsnio naikinimas:

### 260bd3b436f2
Tool says: the cited place of the same law has been repealed.
Details: „20^6 straipsnyje“ → Lietuvos Respublikos azartinių lošimų įstatymas 20^6
Reference: „20^6 straipsnyje“ at 10 str. 19 d. 3 p.

---

## Lietuvos Respublikos mokėjimo įstaigų įstatymas
Citing article, whole:
41 straipsnis. Mokėjimo įstaigų bankroto proceso ypatumai
>>> 1. Mokėjimo įstaigų bankroto procedūras reglamentuoja ir Lietuvos Respublikos įmonių bankroto įstatymas, jeigu šis įstatymas ir Finansų įstaigų įstatymas nenustato kitaip.
2. Mokėjimo įstaigos bankroto procedūra vykdoma tik teismo tvarka.
3. Priežiūros institucija turi teisę pateikti teismui pareiškimą dėl bankroto bylos iškėlimo mokėjimo įstaigai. Jeigu pareiškimą teismui dėl bankroto bylos iškėlimo pateikia kiti asmenys, teismas, prieš priimdamas sprendimą dėl bankroto bylos iškėlimo mokėjimo įstaigai, privalo gauti priežiūros institucijos išvadą dėl mokėjimo įstaigos nemokumo. Priežiūros institucija šią išvadą pateikia per 5 darbo dienas nuo prašymo pateikti išvadą gavimo dienos.
4. Mokėjimo įstaigos administratorius lėšas, į kurias pagal šio įstatymo 17 straipsnį negali būti nukreipiamas išieškojimas pagal mokėjimo įstaigos prievoles, grąžina mokėjimo paslaugų vartotojams.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Lietuvos Respublikos
mokėjimo įstaigų įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2015 m. lapkričio 25 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/2366 dėl mokėjimo paslaugų vidaus rinkoje, kuria iš dalies keičiamos direktyvos 2002/65/EB, 2009/110/EB ir 2013/36/ES bei Reglamentas (ES) Nr. 1093/2010 ir panaikinama Direktyva 2007/64/EB, su paskutiniais pakeitimais, padarytais 2024 m. kovo 13 d. Europos Parlamento ir Tarybos reglamentu (ES) 2024/886.
2. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2556, kuria iš dalies keičiamos direktyvos 2009/65/EB, 2009/138/EB, 2011/61/ES, 2013/36/ES, 2014/59/ES, 2014/65/ES, (ES) 2015/2366 ir (ES) 2016/2341 dėl finansų sektoriaus skaitmeninės veiklos atsparumo.
3. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos reglamentas (ES) 2022/2554 dėl skaitmeninės veiklos atsparumo finansų sektoriuje, kuriuo iš dalies keičiami reglamentai (EB) Nr. 1060/2009, (ES) Nr. 648/2012, (ES) Nr. 600/2014, (ES) Nr. 909/2014 ir (ES) 2016/1011.
_________________
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo 13 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo 12, 32 ir 33 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 4, 6 ir 8 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 6, 13 ir 31 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 5 ir 19 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 21, 23, 24, 26, 29, 30, 31, 33, 34 straipsnių pakeitimo ir 22, 25 straipsnių pripažinimo netekusiais galios įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 pakeitimo įstatymo Nr. XIII-1093 1 ir 2 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 8 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 17 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 8, 33 ir 37 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 5, 7, 18 ir 29 straipsnių pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 17 straipsnio ir priedo pakeitimo ir Įstatymo papildymo 21-1 straipsniu įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 2, 5, 6, 19, 22, 34 straipsnių ir priedo pakeitimo įstatymas

### 40fc865c2112
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
5 straipsnis. Senaties terminų ir teisenos taikymas
1. Šio įstatymo 3 straipsnyje numatytais atvejais administracinį teisės pažeidimą perkvalifikavus pagal Administracinių nusižengimų kodeksą, taikomi Administracinių teisės pažeidimų kodekso 35 straipsnyje nustatyti terminai.
2. Administracinių teisės pažeidimų, dėl kurių protokolai, o Administracinių teisės pažeidimų kodekso 262 straipsnyje nurodytais atvejais – pareiškimai surašyti po 2017 m. sausio 1 d., teisena vyksta pagal Administracinių nusižengimų kodeksą.
>>> 3. Administracinių teisės pažeidimų, dėl kurių protokolai, o Administracinių teisės pažeidimų kodekso [[262 straipsnyje]] nurodytais atvejais – pareiškimai surašyti iki 2017 m. sausio 1 d. ir kurie buvo perkvalifikuoti vadovaujantis šio įstatymo 4 straipsniu, teisena vyksta pagal Administracinių nusižengimų kodeksą.
4. Kitais, šio straipsnio 2 ir 3 dalyse nenurodytais, atvejais teisena vyksta pagal iki 2017 m. sausio 1 d. galiojusį Administracinių teisės pažeidimų kodeksą.

### 141d53962efe
Tool says: a law that is no longer in force is cited.
Details: „262 straipsnyje“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „262 straipsnyje“ at 5 str. 3 d.
Register: the cited law is not in force since 2017-01-01.

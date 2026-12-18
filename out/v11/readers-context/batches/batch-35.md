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

## Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymų, kurių galiojimas laikinai pratęsiamas, sąrašas
¶1 Patvirtinti Lietuvos Respublikos teritorijoje galiojančių įstatymų, kurie buvo priimti iki 1990 m. kovo 11 d. ir kurių galiojimas laikinai pratęsiamas, sąrašą ir į jį įrašyti šiuos įstatymus bei pratęsti jų galiojimą:
1) Lietuvos Respublikos baudžiamąjį kodeksą, priimtą 1961 m. birželio 26 d., (Žin., 1961, Nr. 18-147) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
2) Lietuvos Respublikos baudžiamojo proceso kodeksą, priimtą 1961 m. birželio 26 d., (Žin., 1961, Nr. 18-148) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
3) Neteko galios nuo 2001-12-29
4) Neteko galios nuo 2001-07-01
5) Neteko galios nuo 2001-12-29
6) Lietuvos Respublikos pataisos darbų kodeksą, priimtą 1971 m. liepos 15 d., (Žin., 1971, Nr. 20-142) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
7) Lietuvos Respublikos darbo įstatymų kodeksą, priimtą 1972 m. birželio 1 d. (Žin., 1972, Nr. 18-137), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
>>> 8) Lietuvos Respublikos administracinių teisės pažeidimų kodeksą, priimtą 1984 m. gruodžio 13 d., (Žin., 1985, Nr. 1-1) su vėlesniais pakeitimais ir papildymais – iki bus priimtas ir įsigalios naujos redakcijos įstatymas, keičiantis visą Lietuvos Respublikos administracinių teisės pažeidimų kodeksą;
9) Lietuvos Respublikos referendumo įstatymą, priimtą 1989 m. lapkričio 3 d. (Žin., 1989, Nr. 33-445), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
10) Lietuvos Respublikos tautinių mažumų įstatymą, priimtą 1989 m. lapkričio 23 d., (Žin., 1989, Nr. 34-485; 1991, Nr. 4-117) – iki 2010 m. sausio 1 d.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 Lietuvos Respublikos aplinkos oro apsaugos įstatymas
3.
¶9 Lietuvos Respublikos Seimas, Įstatymas
¶10 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
4.
¶11 Lietuvos Respublikos Seimas, Įstatymas
¶12 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
5.
¶13 Lietuvos Respublikos Seimas, Įstatymas
¶14 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
6.
¶15 Lietuvos Respublikos Seimas, Įstatymas
¶16 Lietuvos Respublikos civilinio proceso kodekso pakeitimo ir papildymo įstatymas
7.
¶17 Lietuvos Respublikos Seimas, Įstatymas
¶18 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
8.
¶19 Lietuvos Respublikos Seimas, Įstatymas
¶20 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
9.
¶21 Lietuvos Respublikos Seimas, Įstatymas
¶22 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
10.
¶23 Lietuvos Respublikos Seimas, Įstatymas
¶24 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
11.
¶25 Lietuvos Respublikos Seimas, Įstatymas
¶26 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
12.
¶27 Lietuvos Respublikos Seimas, Įstatymas
¶28 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
13.
¶29 Lietuvos Respublikos Seimas, Įstatymas
¶30 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
14.
¶31 Lietuvos Respublikos Seimas, Įstatymas
¶32 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
15.
¶33 Lietuvos Respublikos Seimas, Įstatymas
¶34 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
16.
¶35 Lietuvos Respublikos Seimas, Įstatymas
¶36 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
17.
¶37 Lietuvos Respublikos Seimas, Įstatymas
¶38 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
18.
¶39 Lietuvos Respublikos Seimas, Įstatymas
¶40 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
19.
¶41 Lietuvos Respublikos Seimas, Įstatymas
¶42 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
20.
¶43 Lietuvos Respublikos Seimas, Įstatymas
¶44 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
21.
¶45 Lietuvos Respublikos Seimas, Įstatymas
¶46 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas

### 698abad87407
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.

---

## Lietuvos Respublikos visuomenės sveikatos priežiūros įstatymas
Citing article, whole:
15^1 straipsnis. Visuomenės sveikatos priežiūrą reglamentuojančių teisės aktų
aiškinimas ir konsultacijų teikimas
1. Apibendrintus visuomenės sveikatos priežiūros veiklą reglamentuojančių teisės aktų taikymo visuomenės sveikatos priežiūros veiklos klausimais išaiškinimus teikia ir skelbia Sveikatos apsaugos ministerija jos nustatyta tvarka.
>>> 2. Konsultacijos visuomenės sveikatos priežiūros veiklos klausimais Viešojo administravimo įstatymo [[36^3 straipsnio]] pagrindu teikiamos Sveikatos apsaugos ministerijos nustatyta tvarka.
Trečiasis skirsnis
VALSTYBINIS VISUOMENĖS SVEIKATOS PRIEŽIŪROS REGULIAVIMAS

Cited law (Lietuvos Respublikos viešojo administravimo įstatymas): there is no heading „36^3 straipsnis“ in the law today.
Straipsnio „36^3 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 35, 36, 37 (iš viso antraščių: 41).

### 49238f2d2f09
Tool says: the cited place does not exist in the other law.
Details: „36^3 straipsnio“ → Lietuvos Respublikos viešojo administravimo įstatymas 36^3
Reference: „36^3 straipsnio“ at 15^1 str. 2 d.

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

---

## Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. Buvusių VSK kadrinių darbuotojų veiklos tyrimas
1. Buvę SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB - toliau VSK) kadriniai darbuotojai, dirbantys įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MG […]
2. Buvę VSK kadriniai darbuotojai, prašantys priimti juos dirbti įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadr […]
3. Darbdavys (jo įgaliotas atstovas) privalo pranešimą apie darbuotojo buvusį darbą VSK, gautą ne iš jo paties, bet kitu teisėtu būdu arba iškilus neaiškumui dėl darbuoto […]
4. Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas privalo pateikti darbdaviui šio straipsnio 3 dalyje nurodytą bendrą išva […]
>>> 5. Jeigu Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas pateikia bendrą išvadą, kad asmuo negali dirbti įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos” 2 straipsnyje nurodytose institucijose, įmonėse, įstaigose, organizacijose, darbdavys (jo įgaliotas atstovas) privalo ne vėliau kaip kitą darbo dieną po išvados gavimo atleisti darbuotoją iš darbo. Tokie darbuotojai atleidžiami iš darbo pagal Darbo sutarties įstatymo 26 straipsnio 14 punktą - kai darbo sutartis prieštarauja įstatymų reikalavimams (Darbo sutarties įstatymo [[31 straipsnis]]), nepaisant to, kad toks atleidimo pagrindas nenustatytas šių asmenų atleidimą iš darbo reglamentuojančiuose specialiuose įstatymuose (statutuose).
6. Jeigu per šio straipsnio 4 dalyje nurodytą laiką Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas negali pateikti bendros […]
7. Nušalintam nuo darbo (pareigų) darbuotojui sustabdomas darbo užmokesčio mokėjimas. Jeigu per darbuotojo nušalinimo nuo darbo (pareigų) laiką darbdaviui nepateikiama ši […]
8. Jeigu asmuo, kuris buvo VSK darbuotoju, ne vėliau kaip per 20 dienų nuo šio įstatymo įsigaliojimo dienos praneša darbdaviui, kad jis buvo VSK kadriniu darbuotoju ir dė […]
9. Advokatas, kuris buvo VSK kadriniu darbuotoju, apie tai per 20 dienų nuo įstatymo įsigaliojimo turi raštu pranešti Lietuvos advokatų tarybai ir teisingumo ministrui.
10. Lietuvos advokatų taryba, gavusi iš advokato informaciją apie jo darbą VSK ir atitinkamą informaciją iš Lietuvos gyventojų genocido ir rezistencijos tyrimo centro bei […]
11. Jeigu informacija apie advokato darbą VSK yra gauta ne iš paties advokato, o kitu teisėtu būdu ir ją patvirtina Lietuvos gyventojų genocido ir rezistencijos tyrimo ce […]
12. Pagal įstatymą “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos” VSK kadriniu darbuo […]
13. Vertinant, ar buvę VSK kadriniai darbuotojai tyrė tik kriminalines bylas, kriminalinėmis nelaikomos bylos, kai politiškai persekiojamiems asmenims apgaulingai buvo ta […]

### a0ad9c5b7cf5
Tool says: a law that is no longer in force is cited.
Details: „31 straipsnis“ → Lietuvos Respublikos darbo sutarties įstatymas darbo sutarties įstatymo
Reference: „31 straipsnis“ at 1 str. 5 d.
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, whole:
222 straipsnis. Piniginis vienetas
>>> ¶1 Šiame įstatyme eurais nurodytus dydžius, kurių indeksavimas numatomas Europos Sąjungos teisės aktuose, taip pat šio įstatymo [[126 straipsnio 3 dalyje]] nurodytą dydį indeksuoja priežiūros institucija, atsižvelgdama į Europos vartotojų kainų indeksą, skelbiamą Eurostato, jeigu Europos Sąjungos teisės aktuose nenumatyta kitaip.

Cited law (Lietuvos Respublikos draudimo įstatymas), 126 straipsnis today:
126 straipsnis. Išperkamosios sumos išmokėjimas
1. Jeigu su kapitalo kaupimu susijusi gyvybės draudimo sutartis nutraukiama arba kitaip pasibaigia prieš terminą ar jeigu draudikas įgyvendina įstatymų ar draudimo sutarties suteikiamą teisę atsisakyti mokėti draudimo išmoką arba ją sumažinti, draudėjui išmokama suma privalo būti ne mažesnė už išperkamąją sumą.
2. Jeigu gyvybės draudimo sutartį pripažinus negaliojančia draudėjo naudai taikoma restitucija, draudikas privalo grąžinti draudėjui išperkamąją sumą, jeigu ji yra didesnė už draudėjo sumokėtas draudimo įmokas.
3. Apskaičiuojant išperkamąją sumą, sukauptas draudėjo kapitalas negali būti mažinamas kitais mokesčiais ar draudiko nepadengtomis sąnaudomis, išskyrus draudimo sutarties nutraukimo mokestį, kurio dydis turi atitikti tik su draudimo sutarties nutraukimu susijusias tiesiogines išlaidas arba turi būti lygus 2 procentams sukaupto kapitalo vertės ir negali būti didesnis negu 50 eurų.
4. Išperkamosios sumos apskaičiavimo ir mokėjimo tvarka ir apytikriai išperkamosios sumos dydžiai turi būti nurodyti gyvybės draudimo sutartyje.

OLDER EDITION (2018-10-01) of the cited article:
126 straipsnis. Išperkamosios sumos išmokėjimas
1. Jeigu su kapitalo kaupimu susijusi gyvybės draudimo sutartis nutraukiama arba kitaip pasibaigia prieš terminą ar jeigu draudikas įgyvendina įstatymų ar draudimo sutarties suteikiamą teisę atsisakyti mokėti draudimo išmoką arba ją sumažinti, draudėjui išmokama suma privalo būti ne mažesnė už išperkamąją sumą.
2. Jeigu gyvybės draudimo sutartį pripažinus negaliojančia draudėjo naudai taikoma restitucija, draudikas privalo grąžinti draudėjui išperkamąją sumą, jeigu ji yra didesnė už draudėjo sumokėtas draudimo įmokas.
3. Išperkamosios sumos apskaičiavimo ir mokėjimo tvarka ir apytikriai išperkamosios sumos dydžiai turi būti nurodyti gyvybės draudimo sutartyje.

OLDER EDITION (2018-10-01) of the citing provision (222 str. 1 d.):
Šiame įstatyme eurais nurodytus dydžius, kurių indeksavimas numatomas Europos Sąjungos teisės aktuose, taip pat šio įstatymo 126 straipsnio 3 dalyje nurodytą dydį indeksuoja priežiūros institucija, atsižvelgdama į Europos vartotojų kainų indeksą, skelbiamą Eurostato, jeigu Europos Sąjungos teisės aktuose nenumatyta kitaip.

### 167d503bcac3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „126 straipsnio 3 dalyje“ veda į  draudimo įstatymas 126 str. 3 d., bet tekstas, kuris ten buvo 2018-10-01 redakcijoje, dabar yra 126 str. 4 d.
Reference: „126 straipsnio 3 dalyje“ at 222 str. 1 d.

---

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
58 straipsnis. Perėjimo nuo vieneto pelno arba pajamų apskaičiavimo ir
apmokestinimo pagal Juridinių asmenų pelno mokesčio įstatymą bei
Fizinių asmenų pajamų mokesčio laikinojo įstatymo IV skyrių tvarka
>>> 1. Jokioms Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatyme bei Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinajame įstatyme nustatytoms lengvatoms, įskaitant ilgalaikiam materialiajam turtui ir kompiuterių programoms taikomas investicijų lengvatas, tęstinumas netaikomas, jei šis straipsnis nenustato ko kita.
2. Mokesčio mokėtojams, kuriems iki šio Įstatymo įsigaliojimo dienos buvo taikomos Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymo 8 straipsnyje ir Lietuvos […]
3. Jeigu po šio Įstatymo įsigaliojimo dienos ilgalaikis materialusis turtas arba kompiuterių programos, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Res […]
4. Ilgalaikio materialiojo turto arba kompiuterių programų, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Respublikos juridinių asmenų pelno mokesčio įst […]
5. Nuo 2002 metų prasidėjusiu mokestiniu laikotarpiu gauti dividendai apmokestinami taikant šiuos pelno mokesčio tarifus:
1) Lietuvos vienetų gaunami dividendai iš kitų Lietuvos ir užsienio vienetų apmokestinami taikant 29 procentų pelno mokesčio tarifą ir šiems dividendams netaikomos šio Įs […]
2) užsienio vienetų iš Lietuvos vienetų gaunami dividendai apmokestinami taikant 29 procentų pelno mokesčio tarifą ir šiems dividendams netaikomos šio Įstatymo 33 straips […]
6. Jei beviltiškomis laikomų skolų suma susidarė iki šio Įstatymo įsigaliojimo dienos, šio Įstatymo 25 straipsnio 1 dalies nuostatos taikomos tik toms skoloms, kurios buv […]
7. Iš draudimo įmonių (draudikų) gautos draudimo išmokos neapmokestinamos pagal draudimo sutartis, sudarytas iki 2002 m. sausio 1 d.
8. 2002 metais prasidėjusiu mokestiniu laikotarpiu avansinis pelno mokestis, kurį mokesčio mokėtojas privalo sumokėti pagal pateiktą avansinio pelno mokesčio deklaraciją, […]
1) avansinis pelno mokestis už pirmuosius 4 mokestinio laikotarpio mėnesius apskaičiuojamas pagal faktiškai apskaičiuotą pelno (pajamų) mokesčio sumą už mokestinį laikota […]
2) vienetas, kuris įrodo, kad mokestiniu laikotarpiu, prasidėjusiu 2002 metais, jo pajamos yra 25 procentais ir daugiau mažesnės už 2001 metais prasidėjusio mokestinio la […]
3) vienetas gali pasirinkti pelno avansinį mokestį mokėti pagal apskaičiuotą 2002 metais prasidėjusio mokestinio laikotarpio kiekvieno mėnesio pelno mokesčio sumą;
4) mokesčio mokėtojas turi teisę atsižvelgti į pasikeitusį pelno mokesčio tarifą.
9. Avansinio pelno mokesčio deklaracija už pirmuosius keturis 2002 metais prasidėjusio mokestinio laikotarpio mėnesius pateikiama iki mokestinio laikotarpio pirmojo mėnes […]
10. Už 2001 metais prasidėjusį mokestinį laikotarpį pajamų deklaracija arba pelno mokesčio apyskaita kartu su Lietuvos Respublikos buhalterinės apskaitos įstatyme nustaty […]
11. Šio Įstatymo 1 priedėlyje nustatyti nusidėvėjimo arba amortizacijos normatyvai taikomi po šio Įstatymo įsigaliojimo dienos įsigytam ilgalaikiam materialiajam ir nemat […]
12. Vienetai, kurie iki 2002 m. sausio 1 d. pajamas pripažindavo faktišku įplaukų gavimo momentu, tačiau pagal šio Įstatymo nuostatas nebeatitinka pinigų apskaitos princi […]
13. Pagal šio Įstatymo 4 straipsnio nuostatas apmokestinamos palūkanos už Lietuvos vieneto obligacijas, jei jos išleistos po šio Įstatymo įsigaliojimo dienos. Pagal šio Į […]
14. Pagal šio Įstatymo 4 straipsnio nuostatas apmokestinamos palūkanos už Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansų organizacijų, kurių na […]
15. Iki 2003 m. sausio 1 d. neapmokestinamos:
1) palūkanos už Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansų organizacijų, kurių narė yra Lietuvos Respublika ir kurių steigimo sutartys yra  […]
2) pajamos iš Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansinių organizacijų, kurių narė yra Lietuvos Respublika ir kurių steigimo sutartys yra […]
16. Iki atskiro Lietuvos Respublikos Seimo sprendimo laisvųjų ekonominių zonų įmonių, juridinių asmenų, kuriuose dirba riboto darbingumo asmenys, apmokestinamasis pelnas  […]
1) laisvosios ekonominės zonos įmonė, kurioje kapitalo investicijos pasiekė ne mažesnę kaip 1 milijono eurų sumą, 10 mokestinių laikotarpių, pradedant tuo mokestiniu laik […]
2) laisvosios ekonominės zonos įmonė, kurios vidutinis darbuotojų skaičius mokestiniais metais ne mažesnis kaip 20 ir kurioje kapitalo investicijos pasiekė ne mažesnę kai […]
3) juridiniai asmenys, kurių pajamos už pačių pagamintą produkciją sudaro daugiau kaip 50 procentų visų gautų pajamų ir kuriuose dirba riboto darbingumo asmenys, mažina a […]
Riboto darbingumo asmenų dalis tarp visų dirbančių asmenų
Apskaičiuoto pelno mokesčio sumažinimas
Daugiau kaip 50 %
100 %
40–50 %
75 %
30–40 %
50 %
20–30 %
25 %
Asmenų, kuriems taikomas riboto darbingumo asmenų statusas, kategorijas, šių asmenų dalies tarp visų dirbančių asmenų apskaičiavimo metodiką ir šios lengvatos taikymo tva […]
TAR pastaba. 16 dalies nuostatos taikomos po 2017 m. gruodžio 31 d. įregistruotoms laisvosios ekonominės zonos įmonėms. Iki 2018 m. sausio 1 d. įregistruotoms laisvosios  […]
16^1. Šio straipsnio 16 dalies 1 ir 2 punktuose nustatytos mokesčių lengvatos taikomos tokia pačia tvarka ir sąlygomis ir investuotojams, kurie atitinka šio straipsnio 16 […]
TAR pastaba. 16^1 dalies nuostatos taikomos apskaičiuojant 2018 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį
16^2. Juridinis asmuo, kuris įgyvendina stambų projektą pagal galiojančią iki 2035 m. gruodžio 31 d. sudarytą stambaus projekto investicijų sutartį ir kuris mokestiniais  […]
TAR pastaba. 16^2 dalis taikoma apskaičiuojant ir deklaruojant 2026 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
16^3. Juridinis asmuo, kuris įgyvendina stambų projektą pagal galiojančią iki 2035 m. gruodžio 31 d. sudarytą stambaus projekto investicijų sutartį ir kuris mokestiniais  […]
TAR pastaba. 16^3 dalis taikoma apskaičiuojant ir deklaruojant 2026 metų ir vėlesnių mokestinių laikotarpių pelno mokestį
17. Vieneto turto arba turtinio komplekso perdavimas pagal nuomos sandorį šio Įstatymo 38 straipsnio numatytais atvejais apskaičiuojant pelno mokestį apmokestinamas kaip  […]
18. Individualių (personalinių) įmonių ir ūkinių bendrijų 2002 metais sumokėtas avansinis pelno mokestis bei išskaičiuotas (ir sumokėtas) prie šaltinio pelno mokestis įsk […]
19. Bankai, kurių nuo 1997 metais prasidėjusio mokestinio laikotarpio pradžios iki 2002 metais prasidėjusio mokestinio laikotarpio pradžios sudaryti specialieji atidėjima […]

### 3ecfe8e3174d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto aps
Citing article, whole:
3 straipsnis. Planuojama principinė kariuomenės struktūra 2013 metais
1. Nuolatinių junginių, dalinių ir jiems prilygintų karinių vienetų struktūra 2013 metais:
1) sausumos pajėgų – Mechanizuotoji pėstininkų brigada „Geležinis Vilkas“ (Karaliaus Mindaugo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Algirdo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Kęstučio mechanizuotasis pėstininkų batalionas, Didžiosios kunigaikštienės Birutės mechanizuotasis pėstininkų batalionas, Generolo Romualdo Giedraičio artilerijos batalionas, Kunigaikščio Vaidoto tiesioginės paramos logistikos batalionas), Juozo Vitkaus inžinerijos batalionas, Oro gynybos batalionas, Ryšių ir informacinių sistemų batalionas, Sausumos pajėgų mokykla, Krašto apsaugos savanorių pajėgos (penkios rinktinės);
2) karinių oro pajėgų – Aviacijos bazė, Oro erdvės stebėjimo ir kontrolės valdyba;
3) karinių jūrų pajėgų – Karo laivų flotilė, Jūros ir pakrančių stebėjimo tarnyba;
4) specialiųjų operacijų pajėgų – Vytauto Didžiojo jėgerių batalionas, Ypatingos paskirties tarnyba;
5) Logistikos valdybos – Lietuvos didžiojo kunigaikščio Vytenio bendrosios paramos logistikos batalionas, Karo medicinos tarnyba;
6) Mokymo ir personalo valdybos – Didžiojo Lietuvos etmono Jonušo Radvilos mokomasis pulkas;
7) Lietuvos didžiojo kunigaikščio Gedimino štabo batalionas, Karo policija.
2. Bendras ribinis karių skaičius, ribinis profesinės ir privalomosios pradinės karo tarnybos karių, karių savanorių ir kitų aktyviojo rezervo karių, kariūnų skaičius 2013 metais nustatomas iki 14 650. Iš to skaičiaus:
1) profesinės karo tarnybos karių – iki 8 450, iš jų generolų ir admirolų – iki 12, pulkininkų ir jūrų kapitonų – iki 45, pulkininkų leitenantų ir komandorų – iki 150, majorų ir komandorų leitenantų – iki 400;
*2) privalomosios pradinės karo tarnybos karių – 0;
3) karių savanorių ir kitų aktyviojo rezervo karių – ne mažiau kaip 6 000;
4) kariūnų – iki 200.
3. Bendras ribinis civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų skaičius 2013 metais nustatomas iki 200.
*Pastaba. Konstitucinis Teismas, vadovaudamasis Lietuvos Respublikos Konstitucijos 106 straipsnio 4 dalimi, Lietuvos Respublikos Konstitucinio Teismo įstatymo 26 straipsnio 2 dalimi,
>>> praneša, kad nuo šio pranešimo oficialaus paskelbimo „Valstybės žiniose“ dienos iki bus paskelbtas Konstitucinio Teismo nutarimas šioje byloje sustabdomas Lietuvos Respublikos Seimo 2008 m. kovo 13 d. rezoliucijos „Dėl Lietuvos kariuomenės organizavimo principų“ (Žin., 2008, Nr. 47-1753) penktosios pastraipos nuostatos „tikslinga pereiti prie profesinės ir savanorių karo tarnybos pagrindu organizuotos Lietuvos kariuomenės“, šeštosios pastraipos nuostatos ta apimtimi, kuria numatoma išsaugoti privalomąją karo tarnybą tik mobilizacijos atveju, o privalomosios pradinės karo tarnybos poreikį persvarstyti kiekvienais metais Seimo sprendimu tvirtinant ribinius karių skaičius, aštuntosios pastraipos nuostatos ta apimtimi, kuria siūloma Vyriausybei teikti Seimui tvirtinti ribinius karių skaičius, nustatomus atsižvelgiant į perėjimo prie profesinės ir savanorių karo tarnybos pagrindu organizuojamos kariuomenės poreikius, Lietuvos Respublikos Vyriausybės 2008 m. birželio 18 d. nutarimu Nr. 620 „Dėl Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos patvirtinimo“ (Žin., 2008, Nr. 75-2942) patvirtintos Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos 18 punkto nuostatos „bus nustatytas papildomas naujas privalomosios pradinės karo tarnybos atidėjimo pagrindas, numatantis, kad privalomoji pradinė karo ir alternatyvioji krašto apsaugos tarnyba visiems šauktiniams gali būti atidedama, jeigu atitinkamų metų kariuomenės principinę struktūrą reglamentuojantis įstatymas nustato, jog ribinis privalomosios pradinės karo tarnybos karių skaičius yra 0“, Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3460) [[3 straipsnio 2 dalies 2 punkto]], taip pat Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3461) 3 straipsnio 2 dalies 2 punkto galiojimas.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_________________
Konstitucinio Teismo pranešimas:
1.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
DĖL LIETUVOS RESPUBLIKOS SEIMO 2008 M. KOVO 13 D. REZOLIUCIJOS "DĖL LIETUVOS KARIUOMENĖS ORGANIZAVIMO PRINCIPŲ" PENKTOSIOS, ŠEŠTOSIOS IR AŠTUNTOSIOS PASTRAIPŲ NUOSTATŲ, LIETUVOS RESPUBLIKOS VYRIAUSYBĖS 2008 M. BIRŽELIO 18 D. NUTARIMU NR. 620 "DĖL NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS PATVIRTINIMO" PATVIRTINTOS NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS 18 PUNKTO NUOSTATOS, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2008 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2013 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2009 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2014 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO GALIOJIMO SUSTABDYMO
*** Pabaiga ***
Redagavo Aušrinė Trapinskienė (2009-04-07)
[email protected]

Cited law (Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014), 3 straipsnis today:
3 straipsnis. Planuojama principinė kariuomenės struktūra 2014 metais
1. Nuolatinių junginių, dalinių ir jiems prilygintų karinių vienetų struktūra 2014 metais:
1) sausumos pajėgų – Mechanizuotoji pėstininkų brigada „Geležinis Vilkas“ (Karaliaus Mindaugo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Algirdo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Kęstučio mechanizuotasis pėstininkų batalionas, Didžiosios kunigaikštienės Birutės mechanizuotasis pėstininkų batalionas, Generolo Romualdo Giedraičio artilerijos batalionas, Kunigaikščio Vaidoto tiesioginės paramos logistikos batalionas), Juozo Vitkaus inžinerijos batalionas, Oro gynybos batalionas, Ryšių ir informacinių sistemų batalionas, Sausumos pajėgų mokykla, Krašto apsaugos savanorių pajėgos (penkios rinktinės);
2) karinių oro pajėgų – Aviacijos bazė, Oro erdvės stebėjimo ir kontrolės valdyba;
3) karinių jūrų pajėgų – Karo laivų flotilė, Jūros ir pakrančių stebėjimo tarnyba;
4) specialiųjų operacijų pajėgų – Vytauto Didžiojo jėgerių batalionas, Ypatingos paskirties tarnyba;
5) Logistikos valdybos – Lietuvos didžiojo kunigaikščio Vytenio bendrosios paramos logistikos batalionas, Karo medicinos tarnyba;
6) Mokymo ir personalo valdybos – Didžiojo Lietuvos etmono Jonušo Radvilos mokomasis pulkas;
7) Lietuvos didžiojo kunigaikščio Gedimino štabo batalionas, Karo policija.
2. Bendras ribinis karių skaičius, ribinis profesinės ir privalomosios pradinės karo tarnybos karių, karių savanorių ir kitų aktyviojo rezervo karių, kariūnų skaičius 2014 metais nustatomas iki 14 700. Iš to skaičiaus:
1) profesinės karo tarnybos karių – iki 8 450, iš jų generolų ir admirolų – iki 12, pulkininkų ir jūrų kapitonų – iki 45, pulkininkų leitenantų ir komandorų – iki 150, majorų ir komandorų leitenantų – iki 400;
*2) privalomosios pradinės karo tarnybos karių – 0;
3) karių savanorių ir kitų aktyviojo rezervo karių – ne mažiau kaip 6 000;
4) kariūnų – iki 250.
3. Bendras ribinis civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų skaičius 2014 metais nustatomas iki 200.
*Pastaba. Konstitucinis Teismas, vadovaudamasis Lietuvos Respublikos Konstitucijos 106 straipsnio 4 dalimi, Lietuvos Respublikos Konstitucinio Teismo įstatymo 26 straipsnio 2 dalimi,
praneša, kad nuo šio pranešimo oficialaus paskelbimo „Valstybės žiniose“ dienos iki bus paskelbtas Konstitucinio Teismo nutarimas šioje byloje sustabdomas Lietuvos Respublikos Seimo 2008 m. kovo 13 d. rezoliucijos „Dėl Lietuvos kariuomenės organizavimo principų“ (Žin., 2008, Nr. 47-1753) penktosios pastraipos nuostatos „tikslinga pereiti prie profesinės ir savanorių karo tarnybos pagrindu organizuotos Lietuvos kariuomenės“, šeštosios pastraipos nuostatos ta apimtimi, kuria numatoma išsaugoti privalomąją karo tarnybą tik mobilizacijos atveju, o privalomosios pradinės karo tarnybos poreikį persvarstyti kiekvienais metais Seimo sprendimu tvirtinant ribinius karių skaičius, aštuntosios pastraipos nuostatos ta apimtimi, kuria siūloma Vyriausybei teikti Seimui tvirtinti ribinius karių skaičius, nustatomus atsižvelgiant į perėjimo prie profesinės ir savanorių karo tarnybos pagrindu organizuojamos kariuomenės poreikius, Lietuvos Respublikos Vyriausybės 2008 m. birželio 18 d. nutarimu Nr. 620 „Dėl Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos patvirtinimo“ (Žin., 2008, Nr. 75-2942) patvirtintos Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos 18 punkto nuostatos „bus nustatytas papildomas naujas privalomosios pradinės karo tarnybos atidėjimo pagrindas, numatantis, kad privalomoji pradinė karo ir alternatyvioji krašto apsaugos tarnyba visiems šauktiniams gali būti atidedama, jeigu atitinkamų metų kariuomenės principinę struktūrą reglamentuojantis įstatymas nustato, jog ribinis privalomosios pradinės karo tarnybos karių skaičius yra 0“, Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3460) 3 straipsnio 2 dalies 2 punkto, taip pat Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3461) 3 straipsnio 2 dalies 2 punkto galiojimas.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_____________
Konstitucinio Teismo pranešimas:
1.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
DĖL LIETUVOS RESPUBLIKOS SEIMO 2008 M. KOVO 13 D. REZOLIUCIJOS "DĖL LIETUVOS KARIUOMENĖS ORGANIZAVIMO PRINCIPŲ" PENKTOSIOS, ŠEŠTOSIOS IR AŠTUNTOSIOS PASTRAIPŲ NUOSTATŲ, LIETUVOS RESPUBLIKOS VYRIAUSYBĖS 2008 M. BIRŽELIO 18 D. NUTARIMU NR. 620 "DĖL NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS PATVIRTINIMO" PATVIRTINTOS NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS 18 PUNKTO NUOSTATOS, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2008 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2013 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2009 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2014 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO GALIOJIMO SUSTABDYMO
*** Pabaiga ***
Redagavo Aušrinė Trapinskienė (2009-04-08)
[email protected]

### bfb0a940ca5e
Tool says: the cited place does not exist in the other law.
Details: „3 straipsnio 2 dalies 2 punkto“ → Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struk 3 str. 2 d. 2 p.
Reference: „3 straipsnio 2 dalies 2 punkto“ at 3 str. 3 d.

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
26 straipsnis. Šeimos gydytojų rengimas
1. Į šeimos gydytojų studijas leidžiama priimti asmenis, baigusius šio įstatymo 22 straipsnio 2 dalyje nurodytą pagrindinį medicinos gydytojų rengimą, kurio metu rengiamas asmuo įgijo atitinkamų pagrindinių medicinos žinių, ir gavus dokumentą, patvirtinantį jo baigimą.
>>> 2. Šeimos gydytojų studijos, kurias baigus suteikiamas formalios kvalifikacijos įrodymas, išduotas iki 2006 m. sausio 1 d., turi trukti ne trumpiau kaip dvejus metus pagal nuolatinę studijų formą. Jeigu formalios kvalifikacijos įrodymas išduotas po šioje dalyje nurodytos datos, šeimos gydytojų studijos turi trukti ne trumpiau kaip trejus metus pagal nuolatinę studijų formą.
3. Kai į šio įstatymo 22 straipsnyje nurodytą rengimą įeina praktinis rengimas, kuris vykdomas kompetentingos institucijos patvirtintoje ligoninėje, turinčioje atitinkamą medicinos įrangą ir teikiančioje šeimos medicinos paslaugas arba kurioje vykdoma nustatyta šeimos medicinos praktikos dalis, arba centre, kuriame medicinos gydytojai teikia pirminės sveikatos priežiūros paslaugas, tokio praktinio rengimo trukmė, ne ilgesnė kaip vieni metai, gali būti įtraukta į šio straipsnio 2 dalyje nurodytą studijų trukmę, kai to rengimo pažymėjimai išduodami ne anksčiau kaip nuo 2006 m. sausio 1 d.
4. Šio straipsnio 2 ir 3 dalyse numatyta galimybė turi būti suteikiama tik valstybių narių, kuriose šeimos gydytojų rengimas truko dvejus metus nuo 2001 m. sausio 1 d., piliečiams.
5. Šeimos gydytojai rengiami pagal nuolatinę studijų formą, prižiūrint kompetentingoms institucijoms. Daugiau rengimo laiko turi būti skiriama praktikai, o mažiau – teorijai.
6. Šeimos gydytojų praktinis rengimas turi trukti ne trumpiau negu šešis mėnesius kompetentingos institucijos patvirtintoje ligoninėje, turinčioje atitinkamą medicinos įrangą ir teikiančioje atitinkamas paslaugas, arba ne trumpiau negu šešis mėnesius kaip patvirtintos šeimos medicinos praktikos dalis įstaigoje, kurioje medicinos gydytojai teikia pirminės sveikatos priežiūros paslaugas. Prie praktinio rengimo turi prisidėti kitos sveikatos priežiūros institucijos ar struktūros, susijusios su šeimos medicina.
7. Nepažeidžiant minimalios praktinio rengimo trukmės, nustatytos šio straipsnio 6 dalyje, reikalavimo, ne ilgiau kaip šešis mėnesius praktinis rengimas gali vykti ir kitose patvirtintose institucijose ar sveikatos priežiūros struktūrose, susijusiose su šeimos medicina. Būtina, kad tokio rengimo metu rengiamasis dalyvautų medicinos gydytojų, su kuriais jis dirba, profesinėje veikloje ir dalytųsi su ja susijusią atsakomybę.
8. Kompetentinga institucija išduoda šeimos gydytojo formalios kvalifikacijos įrodymą tik tokiu atveju, jeigu turimas šio įstatymo 3 priedo 3.1.1 papunktyje nurodytas pagrindinio medicinos gydytojo formalios kvalifikacijos įrodymas.
9. Kompetentinga institucija gali išduoti šio įstatymo 3 priedo 3.1.4 papunktyje nurodytą formalios kvalifikacijos įrodymą medicinos gydytojui, kuris nebaigė šiame straipsnyje numatyto rengimo, tačiau pabaigė kitokį papildomą rengimą, kurį patvirtina kompetentingos institucijos išduotas šeimos gydytojo formalios kvalifikacijos įrodymas.
10. Kompetentinga institucija negali išduoti šeimos gydytojo formalios kvalifikacijos įrodymo, jeigu asmuo neturi žinių, kurių privaloma įgyti per šiame straipsnyje numatytą rengimą.
11. Lietuvos Respublikos kompetentinga institucija nustato, ar asmens papildomas rengimas ir jau įgyta profesinė patirtis gali pakeisti šiame straipsnyje numatytą šeimos gydytojų rengimą.
12. Kompetentinga institucija gali išduoti šio įstatymo 3 priedo 3.1.4 papunktyje nurodytą formalios kvalifikacijos įrodymą tik tuo atveju, jeigu asmuo turi bent šešių mėnesių šeimos medicinos praktikos arba patirties įstaigoje, kurioje medicinos gydytojai teikia šio straipsnio 5–7 dalyse nurodytas pirminės sveikatos priežiūros paslaugas.

### x10e97a6341b
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2006-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2006-01-01, adopted: 2008-04-03

---

## Civilinis kodeksas
Citing article, whole:
2.58 straipsnis. Juridinio asmens atstovybės reglamentavimas
1. Atstovybėms ir jų veiklai taikomos šios knygos II dalies normos tiek, kiek jos neprieštarauja atstovybės esmei, ir atsižvelgiant į šiame straipsnyje numatytus ypatumus.
>>> 2. Atstovybės dokumentuose, nurodytuose šio kodekso 2.44 straipsnyje, turi būti pateikiama tokia pat informacija ir apie juridinį asmenį, išskyrus informaciją, nurodytą šio kodekso [[2.44 straipsnio 3 dalyje]], jei atstovybės steigėjas yra užsienio juridinis asmuo ar kita organizacija.
3. Užsienio juridinis asmuo ar kita organizacija, įregistravę atstovybę, privalo informuoti juridinių asmenų registrą apie pateiktų registrui juridinio asmens dokumentų ir duomenų pasikeitimus ir apie juridinio asmens teisinį statusą.
V SKYRIUS
JURIDINIO ASMENS STEIGIMAS

Cited law (Civilinis kodeksas), 2.44 straipsnis today:
2.44 straipsnis. Juridinio asmens dokumentuose nurodoma informacija
1. Juridinio asmens dokumentuose, kuriuos jis naudoja turėdamas santykių su kitais subjektais, (raštuose, sąskaitose, prekybos dokumentuose ir t. t.) privalo būti nurodyta:
1) juridinio asmens pavadinimas;
2) juridinio asmens teisinė forma;
3) juridinio asmens buveinė;
4) juridinio asmens Nacionalinės elektroninių siuntų pristatymo naudojant pašto tinklą informacinės sistemos elektroninio pristatymo dėžutės (toliau – elektroninio pristatymo dėžutė) adresas;
5) juridinio asmens kodas;
6) registras, kuriame kaupiami ir saugomi duomenys apie tą juridinį asmenį.
2. Jeigu juridinis asmuo yra bankrutuojantis ar likviduojamas, apie tai taip pat turi būti pažymima šio straipsnio 1 dalyje nurodytuose dokumentuose.
3. Neteko galios nuo 2012-04-14
4. Jei šio straipsnio 1 dalyje nurodytuose dokumentuose yra minimas juridinio asmens kapitalas, tai turi būti nurodomas įstatinis kapitalas ir apmokėto įstatinio kapitalo dydis.
5. Dokumentas privalo būti patvirtintas juridinio asmens antspaudu tik tais atvejais, kai pareiga turėti antspaudą nustatyta juridinio asmens steigimo dokumentuose arba įstatymuose.

### 5780dfc2f1a2
Tool says: the cited place of the same law has been repealed.
Details: „2.44 straipsnio 3 dalyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa 2.44 str. 3 d.
Reference: „2.44 straipsnio 3 dalyje“ at 2.58 str. 2 d.

---

## LIETUVOS RESPUBLIKOS PROFESIONALIESIEMS INVESTUOTOJAMS SKIRTŲ KOLEKTYVINIO INVESTAVIMO SUBJEKTŲ VALDYMO ĮMONIŲ ĮSTATYMAS
Citing article, whole:
61 straipsnis. Poveikio priemonių taikymo pagrindai ir tvarka
1. Šiame įstatyme nustatytas poveikio priemones priežiūros institucija taiko, jeigu yra bent vienas iš šių pagrindų:
1) verčiamasi šio įstatymo reglamentuojama veikla, jeigu neturima tam šio įstatymo nustatyta tvarka suteiktos licencijos, leidimo ar kitokio priežiūros institucijos sutikimo, kai licencija, leidimas ar sutikimas yra būtini, ar subjektui suteikta teisė verstis tam tikra veikla apribota pagal šį įstatymą arba atliekami kiti veiksmai ar veikla, kuriuos draudžia šis įstatymas;
2) šio įstatymo nustatyta licencija, leidimai ar pritarimai gauti pateikus priežiūros institucijai klaidingą informaciją arba pasinaudojus kitomis neteisėtomis priemonėmis;
3) nustatytais terminais nepateikiama šio įstatymo, kitų teisės aktų nustatyta ar priežiūros institucijos pareikalauta informacija arba pateikiama neišsami, klaidinga arba netiksli informacija;
4) valdymo įmonė nebeatitinka reikalavimų, kuriais remiantis buvo išduota licencija;
5) pažeisti Reglamente (EB) Nr. 1060/2009, Reglamente (ES) Nr. 2017/1131, Reglamente (ES) 2019/1156, Reglamente (ES) 2019/2088, Reglamento (ES) 2020/852 5, 6 ir 7 straipsniuose ir Reglamente (ES) 2022/2554 nustatyti reikalavimai;
6) valdymo įmonė nesugeba įvykdyti savo įsipareigojimų arba yra duomenų, kad nesugebės to padaryti ateityje;
7) nevykdomi arba netinkamai vykdomi priežiūros institucijos pagal šio įstatymo 58 straipsnį duoti privalomi nurodymai;
8) valdymo įmonės ir investicinės bendrovės-valdytojos vadovais, investicinius sprendimus priimančiais asmenimis išrenkami arba vadovų, investicinius sprendimus priimančių asmenų pareigas eina vienas ar keli asmenys, neatitinkantys šio įstatymo 13 straipsnio 2 dalyje nustatytų reputacijos, kvalifikacijos ir darbo patirties reikalavimų;
9) trukdoma priežiūros institucijai ar jos įgaliotiems asmenims atlikti patikrinimus;
10) padaromi kiti šio įstatymo ar kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimai.
2. Poveikio priemonių taikymo tvarką nustato Lietuvos banko įstatymas.
3. Kolektyvinio investavimo subjekto, kurio investiciniai vienetai ar akcijos siūlomi viešai ar viešai siūloma įnešti įnašus pažeidžiant Vertybinių popierių įstatyme ir Reglamente (ES) 2017/1129 nustatytus prospekto rengimo, tvirtinimo ir paskelbimo reikalavimus (išskyrus Vertybinių popierių įstatyme ir Reglamente (ES) 2017/1129 numatytas prospektų skelbimo išimtis), valdymo įmonei poveikio priemones priežiūros institucija taiko vadovaudamasi Vertybinių popierių įstatymu ir Lietuvos banko įstatymu.

### x485dc1ba0c5
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2014-05-15, key: ['EU', 'direktyv', '2014/65'], issuer: p su pakeitimais padarytais, dates: {'2014-05-14': 5, '2014-05-15': 3}

---

## Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymas
Citing article, whole:
14 straipsnis. Atsakomybė už įstatymo pažeidimus
Asmenys, pažeidę šį įstatymą, atsako įstatymų nustatyta tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
žemės ūkio, maisto ūkio ir
kaimo plėtros įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
>>> 1. 2009 m. spalio 21 d. Europos Parlamento ir Tarybos direktyva 2009/128/EB, nustatanti Bendrijos veiksmų pagrindus siekiant tausiojo pesticidų naudojimo, su paskutiniais pakeitimais, padarytais 2019 m. liepos 20 d. Europos Parlamento ir Tarybos reglamentu (ES) 2019/1243.
2. 2013 m. vasario 5 d. Europos Tarybos ir Parlamento reglamentas (ES) Nr. 167/2013 dėl žemės ir miškų ūkio transporto priemonių patvirtinimo ir rinkos priežiūros su paskutiniais pakeitimais, padarytais 2019 m. kovo 19 d. Europos Parlamento ir Tarybos reglamentu (ES) 2019/519.
3. 2021 m. gruodžio 2 d. Europos Parlamento ir Tarybos reglamentas (ES) 2021/2115, kuriuo nustatomos valstybių narių pagal bendrą žemės ūkio politiką rengtinų strateginių planų (BŽŪP strateginių planų), finansuotinų iš Europos žemės ūkio garantijų fondo (EŽŪGF) ir iš Europos žemės ūkio fondo kaimo plėtrai (EŽŪFKP), rėmimo taisyklės ir panaikinami reglamentai (ES) Nr. 1305/2013 ir (ES) Nr. 1307/2013.
–––––––––––––––––––
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio ir kaimo plėtros įstatymo pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo 10 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo 2, 4, 5, 7, 8, 9, 10, 12, 13 straipsnių pakeitimo ir papildymo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 papildymo 5-1 straipsniu įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 1, 2, 3, 4 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 10 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 4, 8, 11, 12, 13 straipsnių ir ketvirtojo skirsnio pavadinimo pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2 ir 13 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2, 4, 7, 9 straipsnių ir priedo pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 4, 8, 10 ir 13 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 7, 9 straipsnių ir priedo pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2, 4, 7, 8 ir 13 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2, 4 straipsnių ir priedo pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2, 3, 4, 8, 10 ir 13 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 8 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymo Nr. IX-987 2, 3, 4, 8, 10 ir 13 straipsnių pakeitimo įstatymo Nr. XIV-3115 3, 4, 5, 6 ir 7 straipsnių pakeitimo įstatymas

### xb2d0f1ebc8e
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2019-07-20, key: ['EU', 'reglament', '2019/1243'], issuer: su paskutiniais pakeitimais padarytais, dates: {'2019-06-20': 9, '2019-06-28': 1, '2019-07-20': 1}

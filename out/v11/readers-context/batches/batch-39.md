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

## Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Teisė gauti vaiko priežiūros išmoką
1. Teisę gauti vaiko priežiūros išmoką turi vienas iš tėvų (įtėvių) ar globėjas, ar šio straipsnio 6 dalyje nustatytas sąlygas atitinkantis vienas iš vaiko senelių arba b […]
1) yra apdraustas motinystės socialiniu draudimu, išskyrus atvejus, numatytus šio straipsnio 10, 11 ir 12 dalyse;
2) įstatymų nustatyta tvarka išėjęs jam suteiktų vaiko priežiūros atostogų arba vaiko priežiūros laikotarpiu, išskyrus atvejus, kai vaiko priežiūros atostogos nutraukiamo […]
3) iki pirmosios vaiko priežiūros atostogų dienos turi ne trumpesnį kaip 12 mėnesių per paskutinius 24 mėnesius motinystės socialinio draudimo stažą, išskyrus atvejį, num […]
2. Teisę gauti vaiko priežiūros išmoką už neperleidžiamų dviejų mėnesių trukmės vaiko priežiūros atostogų, numatytų Darbo kodekso 134 straipsnio 3 dalyje, ar vaiko priežiūros laikotarpio, išskyrus atvejus, nustatytus šio straipsnio 1 dalies 2 punkte, dalį turi kiekvienas iš vaiko tėvų (įtėvių) ar globėjų, atitinkančių šio straipsnio 1 dalyje nustatytas sąlygas. Jeigu apdraustajam asmeniui gimsta du ir daugiau vaikų ar apdraustasis asmuo įvaikina arba globoja du ir daugiau vaikų, šioje dalyje nustatytą teisę turintis apdraustasis asmuo turi teisę gauti vaiko priežiūros išmoką už kiekvieną vaiką atskirai, atsižvelgiant į vienu metu gimusių, įvaikintų arba globojamų vaikų skaičių.
3. Vienam iš tėvų (įtėvių) ar globėjų nepasinaudojus neperleidžiamomis dviejų mėnesių trukmės vaiko priežiūros atostogomis, numatytomis Darbo kodekso 134 straipsnio 3 dal […]
>>> 4. Vaiką ne mažiau kaip du paskutinius pasirinktos vaiko priežiūros išmokos mokėjimo trukmės, iki vaikui sueis 18 arba 24 mėnesiai, mėnesius vienas auginantis vienas iš jo tėvų (įtėvių) ar globėjų turi teisę gauti vaiko priežiūros išmoką už papildomą dviejų mėnesių trukmės vaiko priežiūros atostogų dalį, jeigu kitam tėvui (įtėviui) ar globėjui nebuvo išmokėta šio straipsnio [[2 dalyje]] nurodyta vaiko priežiūros išmoka. Jeigu apdraustajam asmeniui gimsta du ir daugiau vaikų ar apdraustasis asmuo įvaikina arba globoja du ir daugiau vaikų, šioje dalyje nustatytą teisę turintis apdraustasis asmuo turi teisę gauti vaiko priežiūros išmoką už kiekvieną vaiką atskirai, atsižvelgiant į vienu metu gimusių, įvaikintų arba globojamų vaikų skaičių.
5. Laikoma, kad vaiką augina vienas iš jo tėvų (įtėvių) ar globėjų, jei Ligos ir motinystės socialinio draudimo išmokų nuostatuose nustatyta tvarka Fondo valdybos teritor […]
1) kitas iš vaiko tėvų (įtėvių) ar globėjų yra miręs ar pripažintas mirusiu;
2) kitas iš vaiko tėvų (įtėvių) ar globėjų yra pripažintas nežinia kur esančiu;
3) kitam iš vaiko tėvų (įtėvių) terminuotai ar neterminuotai yra apribota tėvų valdžia;
4) vaikui, kurio priežiūrai suteiktos vaiko priežiūros atostogos, nenustatyta tėvystė;
5) vaikas, kurio priežiūrai suteiktos vaiko priežiūros atostogos, yra atskirtas nuo vieno iš jo tėvų (įtėvių);
6) kitas iš vaiko tėvų (įtėvių) ar globėjų pripažintas neveiksniu šioje srityje;
7) vaiko gyvenamoji vieta nustatyta su vienu iš jo tėvų (įtėvių), o kitam jo tėvų (įtėvių) apribotas bendravimas su vaiku;
8) kitas iš vaiko globėjų yra atleistas arba nušalintas nuo pareigų;
9) kitas iš vaiko tėvų (įtėvių) ar globėjų atlieka laisvės atėmimo bausmę įkalinimo įstaigoje ir dėl to negali prižiūrėti vaiko;
10) kitam iš vaiko tėvų (įtėvių) ar globėjų nustatytas 75 procentų ir didesnis netekto dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 75 procentų ir didesnis netekto darbin […]
TAR pastaba. Vaiko priežiūros išmoka už Ligos ir motinystės socialinio draudimo įstatymo 22 straipsnio 4 dalyje numatytą papildomą 2 mėnesių trukmės vaiko priežiūros atos […]
11) vaiko, kurio priežiūrai suteiktos vaiko priežiūros atostogos, globėju paskirtas tik vienas asmuo.
6. Vienas iš vaiko senelių ar buvęs vienas iš vaiko tėvų nuolatinių globėjų (rūpintojų) turi teisę gauti vaiko priežiūros išmoką, išskyrus vaiko priežiūros išmoką, skiria […]
1) jis (ji) atitinka šio straipsnio 1 dalyje nustatytas sąlygas;
2) teisę gauti vaiko priežiūros išmoką tam pačiam vaikui prižiūrėti turi bent vienas iš vaiko tėvų.
7. Jeigu apdraustasis asmuo neturi reikiamo motinystės socialinio draudimo stažo, nes šio stažo skaičiavimo laikotarpiu jam buvo suteiktos vaiko priežiūros atostogos, mot […]
8. Jeigu apdraustasis asmuo, gaunantis vaiko priežiūros išmoką, įgyja teisę gauti motinystės išmoką dėl kito vaiko gimimo, globos ar įvaikinimo, jam mokamos abi šios išmo […]
9. Asmeniui, neturinčiam teisės gauti vaiko priežiūros išmokos iš Valstybinio socialinio draudimo fondo lėšų ir atitinkančiam Išmokų vaikams įstatyme nustatytas sąlygas,  […]
10. Vaiko priežiūros išmoką gaunančiam vienam iš tėvų (įtėvių) ar globėjui, ar vienam iš senelių, ar buvusiam vienam iš vaiko tėvų nuolatinių globėjų (rūpintojų), tapusia […]
11. Šio straipsnio 1 dalies 3 punkte nurodytą motinystės socialinio draudimo stažą turinčiam vienam iš tėvų (įtėvių) ar globėjui, ar vienam iš senelių, ar buvusiam vienam […]
12. Vienam iš tėvų (įtėvių) ar globėjų, gaunančiam pajamas iš sporto ar atlikėjo veiklos arba pagal autorines sutartis, kuris nėra apdraustas motinystės socialiniu draudi […]

Cited place: in the same article, shown above.

OLDER EDITION (2022-04-01) of the cited article:
22 straipsnis. Teisė gauti vaiko priežiūros išmoką
1. Teisę gauti vaiko priežiūros išmoką turi vienas iš tėvų (įtėvių) ar globėjas, ar vienas iš vaiko senelių (jeigu jis atitinka šioje dalyje nustatytas sąlygas ir tik tuo […]
1) yra apdraustas motinystės socialiniu draudimu, išskyrus atvejus, numatytus šio straipsnio 5, 6 ir 7 dalyse;
2) įstatymų nustatyta tvarka išleistas vaiko priežiūros atostogų, išskyrus pirmaisiais vaiko auginimo metais (iki vaikui sueis vieni metai arba pirmaisiais įvaikinto vaik […]
3) iki pirmosios vaiko priežiūros atostogų dienos turi ne trumpesnį kaip 12 mėnesių per paskutinius 24 mėnesius motinystės socialinio draudimo stažą, išskyrus šio straips […]
2. Jeigu apdraustasis asmuo neturi reikiamo motinystės socialinio draudimo stažo, nes šio stažo skaičiavimo laikotarpiu jam buvo suteiktos vaiko priežiūros atostogos, motinystės socialinio draudimo stažas jam skaičiuojamas iš 24 mėnesių laikotarpio, buvusio iki vaikui, kurio priežiūrai apdraustajam asmeniui suteiktos atostogos, suėjo 2 metai.
3. Jeigu apdraustasis asmuo, gaunantis vaiko priežiūros išmoką, įgyja teisę gauti motinystės išmoką dėl kito vaiko gimimo, globos ar įvaikinimo, jam mokamos abi šios išmo […]
4. Asmeniui, neturinčiam teisės gauti vaiko priežiūros išmokos iš Valstybinio socialinio draudimo fondo lėšų ir atitinkančiam Išmokų vaikams įstatyme nustatytas sąlygas,  […]
5. Vienam iš tėvų (įtėvių) ar globėjui, ar vienam iš senelių, gaunančiam vaiko priežiūros išmoką, kuriam pasibaigė darbo sutartis arba kuris buvo atleistas iš tarnybos, v […]
6. Vienam iš tėvų (įtėvių) ar globėjui, ar vienam iš senelių, turinčiam šio straipsnio 1 dalies 3 punkte nurodytą motinystės socialinio draudimo stažą, kuriam pasibaigė d […]
7. Vienam iš tėvų (įtėvių) ar globėjų, gaunančiam pajamas iš sporto ar atlikėjo veiklos arba pagal autorines sutartis, kuris nėra apdraustas motinystės socialiniu draudim […]

### 02ba0b6a156c
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  ligos ir motinystės socialinio draudimo įstatymas 22 str. 2 d., bet tekstas, kuris ten buvo 2022-04-01 redakcijoje, dabar yra 22 str. 7 d.
Reference: „2 dalyje“ at 22 str. 4 d.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
50 straipsnis.
1. Akcinės bendrovės ir uždarosios akcinės bendrovės turi pataisyti savo įstatus pagal šį įstatymą ir įregistruoti juos per 9 mėnesius nuo šio įstatymo įsigaliojimo Įmonių rejestro įstatymo nustatyta tvarka. Per šį laiką neperregistravusios įstatų bendrovės likviduojamos Lietuvos Respublikos Vyriausybės nustatyta tvarka.
2. Akcinės bendrovės ir uždarosios akcinės bendrovės, kurių įstatinis kapitalas mažesnis už šio įstatymo nustatytą minimalų dydį, per 2 metus nuo įstatymo paskelbimo turi atitinkamai padidinti bendrovės įstatinį kapitalą. Bendrovės, neįvykdžiusios šio reikalavimo, turi būti reorganizuotos arba likviduotos Lietuvos Respublikos įstatymų nustatyta tvarka.
>>> 3. Valstybinės ir valstybinės akcinės įmonės, išskyrus valstybines įmones, kurių Lietuvos Respublikos Vyriausybė nenumato iki 2000 metų nei akcionuoti, nei privatizuoti, taip pat individualios (personalinės) įmonės, kurioms suteiktos juridinio asmens teisės, turi būti reorganizuotos į bendroves Lietuvos Respublikos Vyriausybės nustatyta tvarka ir per 9 mėnesius nuo šio įstatymo įsigaliojimo įregistruotos Lietuvos Respublikos įmonių rejestre. Nurodytas laikas įmonėms, tęsiančioms privatizavimą pagal Valstybinio turto pirminio privatizavimo įstatymą, skaičiuojamas nuo jų privatizavimo termino pabaigos. Lietuvos Respublikos Vyriausybė turi parengti ir iki 1994 m. lapkričio 1 d. pateikti Seimui tvirtinti tokių įmonių sąrašą (nurodydama įstatinį kapitalą) ir Lietuvos Respublikos valstybės ir savivaldybių įmonių įstatymo projektą.
4. Lietuvos Respublikoje įregistruoto komercinio (akcinio) banko akcijų bendra vertė kitose bendrovėse, išskyrus komercinius (akcinius) bankus ir tiesiogiai bankus aptarnaujančias bendroves, negali būti didesnė kaip 10 procentų banko pagrindinio kapitalo, įregistruoto Lietuvos banke.
5. Lietuvos Respublikos akcinių bendrovių įstatymą (Žin., 1990, Nr. 24-594; 1993, Nr. 52-996, Nr. 62-1169) pripažinti netekusiu galios.
6. Neteko galios 1994-12-31.
6. Lietuvos Respublikos valstybinių įmonių įstatymas (Žin., 1990, Nr. 30-709; 1991, Nr. 4-107; 1992, Nr. 30-914; 1993, Nr. 31-710, Nr. 32-730, Nr. 49-963, Nr. 52-995, Nr. 62-1169) galioja tik valstybinėms įmonėms, kurios įrašytos šio straipsnio trečiojoje dalyje nustatytame įmonių sąraše.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo
2.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo papildymo
3.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 50 straipsnio pakeitimo ir papildymo
4.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo
5.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 45 straipsnio laikino papildymo
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20, 45 straipsnių pakeitimo ir papildymo laikinasis įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20 ir 27 straipsnių pakeitimo ir papildymo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 straipsnio papildymo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10 ir 11 straipsnių papildymo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio papildymo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 ir 45 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 24 ir 26 straipsnių papildymo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10, 20, 37, 37(1), 43, 45 straipsnių pakeitimo ir papildymo įstatymas

### f89e010862b8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-12-01: Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas
Register: the cited law is not in force since 1997-12-01.

---

## Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas
Citing article, whole:
266^1 straipsnis. Pirmos kategorijos narkotinių ar psichotropinių medžiagų pirmtakų (prekursorių) kontrabanda
1. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno ar siuntė pirmos kategorijos narkotinių ar psichotropinių medžiagų pirmtakus (prekursorius),
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno ar siuntė didelį kiekį pirmos kategorijos narkotinių ar psichotropinių medžiagų pirmtakų (prekursorių),
baudžiamas laisvės atėmimu nuo trejų iki septynerių metų.
3. Tas, kas padarė šio straipsnio 1 ar 2 dalyje numatytą veiką, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo ketverių iki septynerių metų.
4. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno ar siuntė labai didelį kiekį pirmos kategorijos narkotinių ar psichotropinių medžiagų pirmtakų (prekursorių),
baudžiamas laisvės atėmimu nuo septynerių iki dvylikos metų.
4. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

### bd8e078e0257
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['4']

---

## LIETUVOS RESPUBLIKOS GELEŽINKELIŲ TRANSPORTO EISMO SAUGOS ĮSTATYMO NR. IX-1905 PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymo sritis
1. Šis įstatymas nustato valstybės institucijų ir įstaigų teises ir pareigas įgyvendinant geležinkelių transporto eismo saugos politiką, geležinkelių transporto eismo saugos reikalavimus, geležinkelių infrastruktūros valdytojų, geležinkelio įmonių (vežėjų) ir kitų asmenų, kurie gali turėti įtakos geležinkelių sistemos saugiam eksploatavimui, teises ir pareigas užtikrinant eismo saugą.
2. Šio įstatymo tikslas – apsaugoti fizinių asmenų gyvybę, sveikatą ir turtą, gerinti geležinkelių transporto eismo sąlygas, taip pat mažinti neigiamą poveikį aplinkai ir užtikrinti bendrųjų geležinkelių transporto eismo saugos tikslų įgyvendinimą ir geležinkelių sistemos sąveikumą.
>>> 3. Šio įstatymo nuostatos, taikytinos geležinkelio įmonėms (vežėjams), mutandis mutandis taikomos kitoms įmonėms (juridiniams asmenims, kitoms organizacijoms, juridinių asmenų, kitų organizacijų filialams), kurios neįgijusios geležinkelio įmonės (vežėjo) licencijos naudojasi geležinkelių infrastruktūra, manevruodamos ir (ar) važiuodamos į geležinkelių infrastruktūros objektų statybos, remonto ir (ar) techninės priežiūros darbų atlikimo vietą ar iš jos.
4. Šio įstatymo reikalavimai taikomi 1 435 mm ir 1 520 mm pločio vėžių geležinkelių tinklams. Kitokio pločio vėžių geležinkelių tinklų techninius reikalavimus ir eismo organizavimo tvarką nustato Lietuvos Respublikos susisiekimo ministras.
5. Šio įstatymo nuostatos yra suderintos su šio įstatymo priede nurodytais Europos Sąjungos teisės aktais.

### x027990bbc84
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: mutandis

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
22 straipsnis. Apmokėjimas už privatizavimo objektą
1. Apmokėti už įsigyjamą privatizavimo objektą privatizavimo subjektai gali tik Lietuvos Respublikos pinigais – litais, o privatizavimo subjektai, įregistruoti užsienyje, – litais, Jungtinių Amerikos Valstijų doleriais, Vokietijos markėmis, Prancūzijos frankais ir Didžiosios Britanijos svarais sterlingų.
>>> 2. Apmokėjimo tvarka ir terminai nustatomi privatizavimo sandoryje. Apmokėti galima ir dalimis, tačiau galutinis apmokėjimas negali būti atidėtas ilgesniam kaip 5 metų laikotarpiui. Kai šis apmokėjimas yra atidedamas, privatizavimo sandoryje atskirame punkte turi būti nustatytas palūkanų dydis bei jų mokėjimo tvarka. Jei už privatizavimo objektą apmoka Lietuvos fizinis asmuo ar jų grupė, tai pagal Gyventojų turto ir pajamų deklaravimo įstatymą turi būti pateikta valstybinės mokesčių inspekcijos pažyma.

### 3f968971107a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1996-05-29: Lietuvos Respublikos gyventojų turto ir pajamų deklaravimo įstatymas
Register: the cited law is not in force since 1996-05-29.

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

---

## Lietuvos Respublikos asociacijų įstatymas
Citing article, whole:
17 straipsnis. Asociacijų pertvarkymo ir pabaigos ypatumai
1. Asociacijos pertvarkomos, pasibaigia (reorganizuojamos ar likviduojamos) Civilinio kodekso nustatyta tvarka.
2. Vienu metu asociacija negali būti ir reorganizuojama, ir pertvarkoma. Jeigu yra priimtas sprendimas reorganizuoti asociaciją, ji turi parengti finansinių ataskaitų rinkinį arba metinę ataskaitą ir pagal šio sprendimo priėmimo dienos duomenis, ir pagal asociacijos reorganizavimo pabaigos dienos duomenis.
TAR pastaba: 2 dalies nuostatų redakcija nuo 2025-07-01:
2. Vienu metu asociacija negali būti ir reorganizuojama, ir pertvarkoma. Jeigu asociacija reorganizuojama, ji turi parengti reorganizavimo pabaigos finansinę ataskaitą pagal paskutinės savo veiklos dienos iki reorganizavimo pabaigos dienos duomenis. Šios ataskaitos turinys detalizuojamas Lietuvos finansinės atskaitomybės standarte
3. Jeigu asociacijoje liko mažiau negu trys nariai, per trisdešimt dienų apie tokį narių sumažėjimą asociacija turi pranešti juridinių asmenų registrui Juridinių asmenų registro nuostatų nustatyta tvarka.
4. Likęs asociacijos turtas ir lėšos, įstatymų nustatyta tvarka patenkinus visus kreditorių reikalavimus ir asociacijos narių reikalavimus dėl asociacijos turto dalies, neviršijančios nario stojamojo įnašo ar mokesčio, iki asociacijos išregistravimo iš juridinių asmenų registro perduodami kitam ar kitiems viešiesiems juridiniams asmenims, kuriuos nustato visuotinis narių susirinkimas ar teismas, priėmę sprendimą likviduoti asociaciją.
5. Be kitų šiame Įstatyme ir Civiliniame kodekse nustatytų pareigų, asociacijos likvidatorius privalo:
1) viešai paskelbti asociacijos įstatuose nurodytame dienraštyje apie asociacijos likvidavimą ir pateikti juridinių asmenų registrui dokumentus, patvirtinančius sprendimą likviduoti asociaciją bei savo duomenis;
2) parengti finansinių ataskaitų rinkinį arba metinę ataskaitą pagal sprendimo dėl likvidavimo priėmimo dienos duomenis, o pagal likvidavimo pabaigos dienos duomenis parengti likvidavimo ataskaitą, kurios turinys detalizuojamas Lietuvos finansinės atskaitomybės standarte;
TAR pastaba. 2 punkto redakcija nuo 2025-07-01:
2) parengti likvidavimo pabaigos finansinę ataskaitą pagal paskutinės asociacijos veiklos dienos iki likvidavimo pabaigos dienos duomenis. Šios ataskaitos turinys detalizuojamas Lietuvos finansinės atskaitomybės standarte. Jeigu nuo finansinių metų pabaigos iki paskutinės asociacijos veiklos dienos iki likvidavimo pabaigos dienos praėjo ne daugiau negu 30 dienų, paskutinių iki likvidavimo pasibaigusių finansinių metų metinių finansinių ataskaitų rinkinys gali būti nerengiamas, jeigu visa reikšminga finansinių metų informacija pateikiama likvidavimo pabaigos finansinėje ataskaitoje.
3) perduoti likusį asociacijos turtą šio Įstatymo nustatyta tvarka;
4) sudaryti asociacijos likvidavimo aktą. Asociacijos likvidavimo akte aprašoma likvidavimo eiga ir patvirtinama, kad atlikti visi su likvidavimu susiję veiksmai;
>>> 5) perduoti dokumentus saugoti Archyvų įstatymo nustatyta tvarka;
6) pateikti juridinių asmenų registro tvarkytojui asociacijos likvidavimo aktą ir kitus dokumentus, reikalingus asociacijai išregistruoti.
TAR pastaba: 6 punkto redakcija nuo 2025-07-01:
6) pateikti Juridinių asmenų registro tvarkytojui iki asociacijos išregistravimo iš Juridinių asmenų registro dienos asociacijos likvidavimo aktą, likvidavimo pabaigos finansinę ataskaitą ir kitus dokumentus, reikalingus asociacijai išregistruoti.
6. Likviduojama asociacija nerengia veiklos ataskaitos. Civilinio kodekso 2.106 straipsnio 2, 3, 4 ir 7 punktuose nustatytais atvejais likviduojamų asociacijų nepatvirtinti finansinių ataskaitų rinkiniai arba metinės ataskaitos Juridinių asmenų registro tvarkytojui pateikiami per 5 mėnesius nuo finansinių metų pabaigos.
TAR pastaba. 17 straipsnio 6 dalies nuostatos taikomas rengiant 2022-01-01 ir vėliau prasidedančių ataskaitinių laikotarpių metinių finansinių ataskaitų rinkinius, veiklos ataskaitas ir metines ataskaitas.
ŠEŠTASIS SKIRSNIS
BAIGIAMOSIOS NUOSTATOS

### c6ef9eaedcb5
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.

---

## Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas
Citing article, whole:
37 straipsnis. Informacijos teikimas visuomenei, valstybės ir savivaldybių institucijoms
1. Informacija apie geriamojo vandens tiekėją, garantinį vandens tiekėją, paviršinių nuotekų tvarkytoją, tiekiamo geriamojo vandens ir teikiamų nuotekų tvarkymo paslaugų kokybę, geriamojo vandens saugą ir kokybę, paviršinių nuotekų tvarkymą, paslaugų teikimo sąlygas ir planuojamus sutarčių pakeitimus, geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros eksploatavimą, modernizavimą, plėtrą, renovaciją, investicijas į geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros plėtrą ir renovaciją, paslaugų kainas ir tarifus, jų struktūrą ir aplinkos ministro tvirtinamame geriamojo vandens tiekimo ir nuotekų tvarkymo paslaugų kokybės reikalavimų apraše nurodyta informacija yra vieša, skelbiama geriamojo vandens tiekėjų, garantinių vandens tiekėjų ir paviršinių nuotekų tvarkytojų interneto svetainėse. Geriamojo vandens tiekėjų, garantinių vandens tiekėjų ir paviršinių nuotekų tvarkytojų interneto svetainėse skelbiama informacija atnaujinama, jeigu yra pakeitimų, bet ne rečiau kaip kartą per metus. Informacija apie prieigą prie geriamojo vandens viešosiose erdvėse skelbiama savivaldybės interneto svetainėse. Informacija atnaujinama, jeigu yra pasikeitimų, bet ne rečiau kaip kartą per metus.
2. Geriamojo vandens tiekėjų, garantinių vandens tiekėjų informacija apie šiuo įstatymu reglamentuojamą licencijuojamą veiklą ar veiklą, kurios kainos reguliuojamos, yra vieša. Paviršinių nuotekų tvarkytojų informacija apie veiklą, kurios kainos reguliuojamos, yra vieša. Valstybės ir savivaldybių institucijos turi teisę gauti iš geriamojo vandens tiekėjų, garantinių vandens tiekėjų, paviršinių nuotekų tvarkytojų visus finansinės atskaitomybės, kitus dokumentus ir informaciją, reikalingą teisės aktų nustatytoms pareigoms vykdyti. Geriamojo vandens tiekėjas, garantinis vandens tiekėjas, paviršinių nuotekų tvarkytojas privalo pateikti reikiamą informaciją per 10 darbo dienų nuo reikalavimo gavimo dienos, jeigu geriamojo vandens tiekėjas, garantinis vandens tiekėjas, paviršinių nuotekų tvarkytojas nenurodo pagrįstų priežasčių, dėl kurių valstybės ir savivaldybių institucijos gali nustatyti ilgesnį terminą informacijai pateikti.
3. Keičiantis geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo paslaugų teikimo kainoms, paviršinių nuotekų tvarkymo paslaugų kainoms, geriamojo vandens tiekėjai, garantiniai vandens tiekėjai, paviršinių nuotekų tvarkytojai viešai (savo interneto svetainėje ar regioninėje spaudoje) informuoja abonentus ir vartotojus apie pasikeitusias ir nustatytas kainas.
4. Abonentų ir vartotojų teises ginančios valstybės institucijos teisės aktų nustatyta tvarka turi teisę gauti iš geriamojo vandens tiekėjų, garantinių vandens tiekėjų, paviršinių nuotekų tvarkytojų informaciją, reikalingą abonentų ir vartotojų teisėms ginti.
>>> 5. Geriamojo vandens tiekėjai, garantiniai vandens tiekėjai, paviršinių nuotekų tvarkytojai, kurie pagal Lietuvos Respublikos įmonių atskaitomybės įstatymo reikalavimus privalo atlikti finansinių ataskaitų auditą, užtikrina, kad pasibaigus kiekvieniems finansiniams metams, per 4 mėnesius būtų atliktas metinių finansinių ataskaitų auditas ir auditoriaus išvada kartu su finansinėmis ataskaitomis pateikta Valstybinei energetikos reguliavimo tarybai ir paskelbta geriamojo vandens tiekėjų, garantinių vandens tiekėjų, paviršinių nuotekų tvarkytojų interneto svetainėse.
DEŠIMTASIS SKIRSNIS
GINČŲ IR SKUNDŲ NAGRINĖJIMAS. SANKCIJŲ SKYRIMO TVARKA

### 6871ee6302a2
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
36^1 straipsnis. Informavimo apie šaukiamą neeilinį visuotinį akcininkų susirinkimą ypatumai
>>> 1. Banko visuotinis akcininkų susirinkimas ne mažesne kaip 2/3 visų susirinkime dalyvaujančių akcininkų akcijų suteikiamų balsų dauguma gali nuspręsti, kad, jeigu pagal šio Įstatymo 75^1 straipsnį bankui yra paskiriamas laikinasis administratorius arba, priežiūros institucijos vertinimu, yra tenkinamos šio Įstatymo [[67 straipsnio 3 dalyje]] nurodytos sąlygos ir būtina padidinti įstatinį kapitalą, siekiant išvengti Finansinio tvarumo įstatymo 42 straipsnyje nustatytų pertvarkymo sąlygų, apie šaukiamą neeilinį visuotinį akcininkų susirinkimą dėl įstatinio kapitalo didinimo gali būti pranešama per trumpesnį laikotarpį, negu nustatyta Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse ar 26^1 straipsnio 3, 4 ir 5 dalyse, arba priimti sprendimą dėl įstatų keitimo, kuris numatytų tokio trumpesnio pranešimo laikotarpio galimybę. Tačiau bet kokiu atveju pranešimas apie šaukiamą neeilinį visuotinį akcininkų susirinkimą turi būti paskelbtas likus ne mažiau kaip 10 dienų iki susirinkimo.
2. Šio straipsnio 1 dalyje nurodytu atveju sutrumpintais terminais šaukiant visuotinį akcininkų susirinkimą netaikomos: Akcinių bendrovių įstatymo 21 straipsnio 1 dalies nuostatos dėl visuotinio akcininkų susirinkimo apskaitos dienos; Akcinių bendrovių įstatymo 25 straipsnio 3 dalyje nustatytas terminas pateikti siūlymams papildyti visuotinio akcininkų susirinkimo darbotvarkę ir 25 straipsnio 5 dalyje nustatyta pareiga ne vėliau kaip likus 10 dienų iki visuotinio akcininkų susirinkimo pranešti akcininkams apie visuotinio akcininkų susirinkimo darbotvarkės papildymus; Akcinių bendrovių įstatymo 26 straipsnio 7 dalyje nustatytas reikalavimas gauti visų akcininkų rašytinį sutikimą, norint sušaukti visuotinį akcininkų susirinkimą nesilaikant Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse nustatytų terminų.
ŠEŠTASIS SKIRSNIS
BANKO KAPITALAS IR PELNO PASKIRSTYMAS

Cited law (Lietuvos Respublikos bankų įstatymas), 67 straipsnis today:
67 straipsnis. Priežiūros institucijos pareigos ir teisės
1. Priežiūros institucija turi teisę:
1) jeigu banko organų priimti sprendimai kelia pavojų banko veiklos stabilumui ir patikimumui, kreiptis į teismą, kad jie, kai yra įstatymuose nustatyti pagrindai, būtų p […]
2) sudaryti sutartis su audito įmonėmis arba auditoriais, turto vertintojais ar kitais tinkamą kvalifikaciją turinčiais asmenimis dėl banko patikrinimo, kad būtų nustatyt […]
3) reikalauti, kad būtų pakeista banko finansinių ataskaitų rinkinius tikrinanti audito įmonė arba auditorius, jeigu audito įmonė ar auditorius neatitinka (nevykdo) įstat […]
4) paskirti nuolatinį priežiūros institucijos atstovą banko veiklai prižiūrėti. Nuolatinis priežiūros institucijos atstovas mutatis mutandis turi teises, nustatytas priež […]
2. Priežiūros institucija Lietuvos banko įstatymo nustatyta tvarka duoda bankui šiuos privalomus nurodymus:
1) per priežiūros institucijos nustatytą terminą pašalinti teisės aktų pažeidimus ar banko veiklos trūkumus;
2) turėti kapitalą, kuris viršytų šiame Įstatyme ir Reglamente (ES) Nr. 575/2013 nustatytus kapitalo reikalavimus, ir (arba) sudaryti tinkamus kapitalo rezervus;
3) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
4) tinkamai įvertinti paskolų vertės sumažėjimą ir suformuoti papildomus specialiuosius atidėjinius ar pagerinti turto valdymo tvarką;
5) nevykdyti tam tikros veiklos, be kita ko, susijusios su indėlių priėmimo ir kitomis operacijomis, nesudaryti tam tikrų sandorių arba sumažinti apimtį tokios veiklos ar […]
6) sumažinti su banko veikla, produktais ir sistemomis, įskaitant tretiesiems asmenims perduotą veiklą, susijusias rizikas;
7) sumažinti kintamąją atlygio dalį kaip procentinę grynųjų pajamų dalį, mokamą banko vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kapitalo bazės išlaiky […]
8) naudoti banko grynąjį pelną nuosavam kapitalui stiprinti;
9) apriboti arba nutraukti dividendų mokėjimą banko akcininkams arba palūkanų mokėjimą banko išleistų ne nuosavybės vertybinių popierių, kurie įtraukiami į banko kapitalą […]
10) priežiūros institucijai pateikti papildomą informaciją arba teikti dažniau, negu nustatyta teisės aktuose, informaciją, reikalingą priežiūros funkcijoms atlikti;
11) vykdyti specialius likvidumo reikalavimus;
12) viešai atskleisti papildomą informaciją;
13) per priežiūros institucijos nustatytą terminą atlikti banko tarpinių finansinių ataskaitų rinkinio auditą;
14) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną banko veiklos pakeitimo ar (ir) nustatytų pažeidimų ir (arba) trūkumų pašalinimo p […]
15) sušaukti banko visuotinį akcininkų susirinkimą arba banko stebėtojų tarybos ar valdybos posėdį ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu b […]
16) banko vadovams atvykti į priežiūros instituciją ir duoti paaiškinimus. Priežiūros institucija apie nurodymą banko vadovams atvykti į priežiūros instituciją turi teisę […]
17) atkurti iki teisės aktų pažeidimo buvusią padėtį;
18) sustabdyti vienos ar kelių finansinių paslaugų teikimą;
19) sustabdyti arba nutraukti mažmeninių ir draudimo principu pagrįstų investicinių produktų paketo platinimą arba prekybą juo;
20) nutraukti Reglamente (ES) Nr. 1286/2014 nustatytų reikalavimų neatitinkančio pagrindinės informacijos investuotojams dokumento viešą skelbimą bei teikimą investuotoja […]
21) vykdyti papildomus reikalavimus dėl banko veiklos rizikos ribojimo arba atlikti kitus veiksmus ar neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidim […]
22) pateikti priežiūros reikalavimų laikymosi atkūrimo planą, parengtą pagal šio Įstatymo ir Reglamento (ES) Nr. 575/2013 reikalavimus, ir nustatyti galutinį šio plano įg […]
23) reikalauti, kad bankas sumažintų riziką, kylančią trumpuoju, vidutinės trukmės ir ilguoju laikotarpiais dėl aplinkosaugos, socialinės ir valdymo rizikos veiksnių, įsk […]
24) reikalauti, kad bankas atliktų testavimą nepalankiausiomis sąlygomis arba atsparumo rizikai vertinimo scenarijų analizę, kaip jie apibrėžiami 2018 m. liepos 19 d. Eur […]
25) reikalauti, kad tais atvejais, kai dėl pozicijų pagrindinės sandorio šalies atžvilgiu kyla pernelyg didelė koncentracijos rizika, bankas sumažintų pozicijas tos pagri […]
3. Šio straipsnio 2 dalyje nustatyti privalomi nurodymai gali būti duodami, kai yra bent vienas iš šių pagrindų:
1) priežiūros institucija nustato teisės aktų, kurių laikymosi priežiūra priskirta jos kompetencijai, pažeidimų arba banko veiklos trūkumų;
2) priežiūros institucija turi įrodymų, kad per ateinančius 12 mėnesių teisės aktai, kurių laikymosi priežiūra priskirta jos kompetencijai, gali būti pažeisti;
3) kyla grėsmė banko veiklos stabilumui ir patikimumui arba visuomenės ir (ar) banko klientų interesams.
4. Priežiūros institucija, nustačiusi, kad bankas pažeidžia šio Įstatymo, Reglamento (ES) Nr. 575/2013, 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos reglamento (ES […]
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba atnaujinti  […]
2) nušalinti arba pakeisti vieną ar daugiau banko stebėtojų tarybos narių, banko valdybos narių, banko administracijos vadovų ar asmenų, priklausančių banko vyresniajai v […]
3) vadovaujantis gaivinimo planu, parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą;
4) pakeisti banko verslo strategiją;
5) pakeisti banko teisinę ir organizacinę ar veiklos struktūrą.
5. Šio straipsnio 2 dalyje nustatyti nurodymai gali būti duodami kartu taikant ir poveikio priemones. Šio straipsnio 4 dalyje nustatyti nurodymai gali būti duodami kartu  […]
6. Bankas privalo įvykdyti šio straipsnio 2 ir 4 dalyse nustatytus privalomus nurodymus priežiūros institucijos nustatytais terminais ir nedelsdamas, ne vėliau kaip kitą  […]
7. Pagal šio straipsnio 2 dalies 2 ir 11 punktus nustatant tinkamą individualaus kapitalo reikalavimo dydį ar tinkamus kapitalo rezervų dydžius, taip pat specialius likvi […]
8. Šio straipsnio 2 dalies 10 punkte nustatytas privalomas nurodymas gali būti duodamas, jeigu bankas tos pačios prašomos informacijos priežiūros institucijai nėra pateik […]
9. Priežiūros institucija, nustačiusi, kad bankas atitinka šio straipsnio 4 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertva […]
10. Priežiūros institucija nuomonę dėl indėlių draudžiamojo įvykio, kaip jis apibrėžtas Indėlių ir įsipareigojimų investuotojams draudimo įstatyme, patvirtinimo raštu pat […]
11. Priežiūros institucijos nustatyta tvarka jos tarnautojai turi teisę dalyvauti banko organų ir banko komitetų darbe – dalyvauti susirinkimuose ar posėdžiuose stebėtojų […]
12. Priežiūros institucija savo nustatyta tvarka ir vadovaudamasi asmens duomenų apsaugą reglamentuojančiais teisės aktais turi teisę kaupti ir kitaip tvarkyti duomenis a […]
13. Jeigu pagal šį Įstatymą pritaikomos banko veiklą ribojančios priemonės arba iškeliama banko likvidavimo byla, kaip jos suprantamos pagal Finansinio tvarumo įstatymo 1 […]
14. Šiame straipsnyje nustatytas teises priežiūros institucija turi ir dėl šio Įstatymo nustatyta tvarka išduotą licenciją turinčio užsienio banko filialo.
15. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 4 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.
16. Priežiūros institucija pertvarkymo instituciją informuoja apie pagal šio straipsnio 2 dalies 2 punkte nustatytus papildomo kapitalo reikalavimo dydžius.

OLDER EDITION (2015-12-03) of the cited article:
67 straipsnis. Priežiūros institucijos pareigos ir teisės
1. Be kitų šiame Įstatyme ir kituose teisės aktuose nustatytų pareigų ir teisių, priežiūros institucija turi teisę:
1) duoti bankui šio straipsnio 2 ir 3 dalyse nustatytus privalomus nurodymus, o bankas privalo juos įvykdyti per priežiūros institucijos nustatytą terminą ir nedelsdamas  […]
2) jeigu banko organų priimti sprendimai kelia pavojų banko veiklos stabilumui ir patikimumui, įstatymų nustatyta tvarka kreiptis į teismą, kad jie, jeigu yra įstatymų nu […]
3) sudaryti sutartis su audito įmonėmis, turto vertintojais ar kitais tinkamą kvalifikaciją turinčiais asmenimis dėl banko patikrinimo, kad būtų nustatyta banko turto ver […]
4) reikalauti, kad būtų pakeista banko finansinių ataskaitų rinkinių auditą atliekanti audito įmonė, jeigu ji ar auditorius neatitinka (nevykdo) įstatymų nustatytų reikal […]
5) pagal šio Įstatymo 68^1 straipsnį reikalauti pateikti priežiūros funkcijai vykdyti reikalingą informaciją ir atlikti priežiūros funkcijai vykdyti reikalingus tyrimus,  […]
6) paskirti nuolatinį priežiūros institucijos atstovą banko veiklai prižiūrėti. Nuolatinis priežiūros institucijos atstovas mutatis mutandis turi teises, numatytas šio Įs […]
2. Priežiūros institucija, nustačiusi teisės aktų pažeidimus ar banko veiklos trūkumus arba turėdama duomenų, kad per ateinančius 12 mėnesių teisės aktai gali būti pažeis […]
1) per priežiūros institucijos nustatytą terminą pašalinti teisės aktų pažeidimus ar banko veiklos trūkumus;
2) turėti kapitalą, kuris viršytų šiame Įstatyme ir Reglamente (ES) Nr. 575/2013 nustatytus kapitalo reikalavimus, ir (arba) sudaryti tinkamus kapitalo rezervus;
3) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
4) tinkamai įvertinti paskolų vertės sumažėjimą ir suformuoti papildomus specialiuosius atidėjinius ar pagerinti turto valdymo tvarką;
5) nevykdyti tam tikros veiklos, nesudaryti tam tikrų sandorių arba sumažinti tokios veiklos arba sandorių apimtį, įskaitant sandorius dėl banko veiklą papildančių paslau […]
6) sumažinti su banko veikla, produktais ir sistemomis susijusią riziką;
7) sumažinti kintamąją atlygio dalį, mokamą banko vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kapitalo bazės išlaikymu;
8) naudoti banko grynąjį pelną nuosavam kapitalui stiprinti;
9) apriboti arba nutraukti dividendų mokėjimą banko akcininkams arba palūkanų mokėjimą banko išleistų ne nuosavybės vertybinių popierių, kurie įtraukiami į banko kapitalą […]
10) priežiūros institucijai pateikti papildomą arba teikti dažniau informaciją, reikalingą priežiūros funkcijoms vykdyti;
11) vykdyti specialius likvidumo reikalavimus;
12) viešai atskleisti papildomą informaciją;
13) per priežiūros institucijos nustatytą terminą atlikti banko tarpinių finansinių ataskaitų rinkinio auditą;
14) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną banko veiklos pakeitimo ar (ir) nustatytų pažeidimų ir (arba) trūkumų pašalinimo p […]
15) sušaukti banko visuotinį akcininkų susirinkimą arba banko stebėtojų tarybos ar valdybos posėdį ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu b […]
16) banko vadovams atvykti į priežiūros instituciją ir duoti paaiškinimus. Priežiūros institucija apie nurodymą banko vadovams atvykti į priežiūros instituciją turi teisę […]
17) vykdyti papildomus reikalavimus dėl banko veiklos rizikos ribojimo arba atlikti kitus veiksmus ar neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidim […]
3. Priežiūros institucija, nustačiusi, kad bankas pažeidžia šio įstatymo, Reglamento (ES) Nr. 575/2013, 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 600/2014 dėl finansinių priemonių rinkų, kuriuo iš dalies keičiamas Reglamentas (ES) Nr. 648/2012 (OL 2014, L 173, p. 84), 3, 4, 5, 6, 7, 14, 15, 16, 17, 24, 25 ir 26 straipsnių reikalavimus, arba turėdama duomenų, kad artimiausiu metu dėl sparčiai blogėjančios finansinės būklės bankas juos pažeis, turi teisę bankui duoti šio straipsnio 2 dalies 14 ir 15 punktuose nustatytus ir šiuos privalomus nurodymus:
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba atnaujinti gaivinimo planą, kai šioje dalyje nustatytų nurodymų taikymą paskatinusios aplinkybės skiriasi nuo galiojančiame gaivinimo plane nustatytų prielaidų, ir įgyvendinti vieną ar daugiau atnaujintame gaivinimo plane nustatytų procedūrų ar priemonių per priežiūros institucijos nustatytą laikotarpį, užtikrinant, kad būtų pašalintos šioje dalyje nustatytų priemonių taikymą paskatinusios aplinkybės;
2) nušalinti arba pakeisti vieną ar daugiau banko stebėtojų tarybos narių, banko valdybos narių, banko administracijos vadovų ar asmenų, priklausančių banko vyresniajai vadovybei, jeigu nustatyta, kad tas asmuo (asmenys) neatitinka šio Įstatymo 34 straipsnyje nustatytų reikalavimų;
3) vadovaujantis gaivinimo planu, parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą;
4) pakeisti banko verslo strategiją;
5) pakeisti banko teisinę ir organizacinę ar veiklos struktūrą.
4. Šio straipsnio 2 dalyje nustatyti nurodymai gali būti duodami kartu taikant ir poveikio priemones. Šio straipsnio 3 dalyje nustatyti nurodymai gali būti duodami kartu  […]
5. Pagal šio straipsnio 2 dalį nustatant tinkamą individualaus kapitalo reikalavimo dydį ar tinkamus kapitalo rezervų dydžius, taip pat specialius likvidumo reikalavimus, […]
6. Priežiūros institucija, nustačiusi, kad bankas atitinka šio straipsnio 3 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertva […]
7. Priežiūros institucijos nustatyta tvarka priežiūros institucijos darbuotojai turi teisę dalyvauti banko organų ir banko komitetų darbe – dalyvauti susirinkimuose ar po […]
8. Priežiūros institucija savo nustatyta tvarka ir vadovaudamasi asmens duomenų apsaugą reglamentuojančiais teisės aktais turi teisę kaupti ir kitaip tvarkyti duomenis ap […]
9. Jeigu pagal šį Įstatymą pritaikomos banko veiklą ribojančios priemonės arba iškeliama banko likvidavimo byla, kaip jie suprantami pagal Finansinio tvarumo įstatymo 121 […]
10. Šiame straipsnyje nustatytas teises priežiūros institucija turi ir dėl šio Įstatymo nustatyta tvarka išduotą licenciją turinčio užsienio banko filialo.
11. Šiame Įstatyme nustatytomis teisėmis priežiūros institucija naudojasi:
1) tiesiogiai;
2) bendradarbiaudama su kitomis priežiūros institucijomis;
3) pasitelkdama kitus asmenis tam tikriems veiksmams atlikti;
4) pasitelkdama teisėsaugos institucijas.
12. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 3 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.

OLDER EDITION (2015-12-03) of the citing provision (36^1 str. 1 d.):
1. Banko visuotinis akcininkų susirinkimas ne mažesne kaip 2/3 visų susirinkime dalyvaujančių akcininkų akcijų suteikiamų balsų dauguma gali nuspręsti, kad, jeigu pagal šio Įstatymo 75^1 straipsnį bankui yra paskiriamas laikinasis administratorius arba, priežiūros institucijos vertinimu, yra tenkinamos šio Įstatymo 67 straipsnio 3 dalyje nurodytos sąlygos ir būtina padidinti įstatinį kapitalą, siekiant išvengti Finansinio tvarumo įstatymo 42 straipsnyje nustatytų pertvarkymo sąlygų, apie šaukiamą neeilinį visuotinį akcininkų susirinkimą dėl įstatinio kapitalo didinimo gali būti pranešama per trumpesnį laikotarpį, negu nustatyta Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse ar 26^1 straipsnio 3, 4 ir 5 dalyse, arba priimti sprendimą dėl įstatų keitimo, kuris numatytų tokio trumpesnio pranešimo laikotarpio galimybę. Tačiau bet kokiu atveju pranešimas apie šaukiamą neeilinį visuotinį akcininkų susirinkimą turi būti paskelbtas likus ne mažiau kaip 10 dienų iki susirinkimo.

### 9098f7099998
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 36^1 str. 1 d.

---

## Lietuvos Respublikos mokesčio už aplinkos teršimą įstatymas
Citing article, whole:
6 straipsnis. Mokesčio lengvatos
1. Mokesčio mokėtojai, įgyvendinantys aplinkos apsaugos priemones, mažinančias teršalų išmetimą į aplinką iš stacionariųjų taršos šaltinių ne mažiau kaip 5 procentais, skaičiuojant nuo faktinio, tačiau ne didesnio už nustatytą didžiausios leidžiamos taršos normatyvą, kiekio, Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka atleidžiami nuo mokesčio už aplinkos teršimą iš stacionariųjų taršos šaltinių už tuos teršalus, kurių kiekis sumažinamas 5 procentais, išskyrus atvejus, kai aplinkos apsaugos priemonei įgyvendinti naudojamos valstybės biudžeto lėšos, taip pat kai įgyvendinamos aplinkos apsaugos priemonės, skirtos biokurui naudoti. Atleidimas nuo mokesčio galioja ne ilgiau kaip 3 metus nuo aplinkos apsaugos priemonės įgyvendinimo pradžios. Jeigu aplinkos apsaugos priemonė nustatytu laiku neįgyvendinama arba negaunamas planuotas efektas, mokestis už aplinkos teršimą iš stacionariųjų taršos šaltinių už visą laikotarpį sumokamas arba išieškomas šio įstatymo ir Mokesčių administravimo įstatymo nustatyta tvarka.
TAR pastaba. 6 straipsnio 1 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2023 metų ir vėlesnių metų mokestinio laikotarpio mokestį už aplinkos teršimą.
2. Nuo mokesčio už aplinkos teršimą iš mobiliųjų taršos šaltinių atleidžiami:
1) mokesčio mokėtojai, teršiantys: iš M1 ir N1 kategorijos kelių transporto priemonių, varomų benzinu ir (ar) dujomis, kurios pirmą kartą registruotos ne anksčiau kaip prieš 4 metus, ir iš M2, M3, N2 ir N3 kategorijų transporto priemonių, kurios pirmą kartą registruotos ne anksčiau kaip prieš 3 metus. Transporto priemonės naudojimo laikotarpis skaičiuojamas nuo transporto priemonės pirmosios registracijos dienos iki mokestinio laikotarpio paskutinės dienos;
2) mokesčio mokėtojai, teršiantys iš transporto priemonių, naudojančių Lietuvos techninės specifikacijos standartus atitinkančius biodegalus: biodyzeliną, atitinkantį standartą LST EN 14214, ir sintetinį dyzeliną, atitinkantį standartą LST EN 15940, – už sunaudotą biodegalų kiekį, kurio sunaudojimas patvirtintas biodegalų įsigijimo dokumentais.
3. Mokesčio mokėtojai, kurie patys išveža iš Lietuvos Respublikos teritorijos gaminius ir (ar) pripildytas pakuotes arba kurių gaminius ir (ar) pripildytas pakuotes iš Lietuvos Respublikos teritorijos išveža tretieji asmenys, yra atleidžiami nuo mokesčio už aplinkos teršimą gaminių ir (ar) pakuočių atliekomis už tokį gaminių ir (ar) pripildytų pakuočių kiekį, koks buvo išvežtas iš Lietuvos Respublikos teritorijos per mokestinį laikotarpį, Vyriausybės ar jos įgaliotų institucijų nustatyta tvarka pateikus dokumentus, patvirtinančius išvežtą iš Lietuvos Respublikos teritorijos gaminių ir (ar) pripildytų pakuočių kiekį.
4. Mokesčio mokėtojai atleidžiami nuo mokesčio už aplinkos teršimą gaminių ir (ar) pakuočių atliekomis už tą gaminių ir (ar) pripildytų pakuočių, išskyrus kombinuotas, plastikines ir polietileno tereftalato (toliau – PET) pakuotes, kiekį, kuris proporcingas įvykdytos gaminių ir (ar) pakuočių atliekų naudojimo ir (ar) perdirbimo užduoties daliai. Mokesčio mokėtojai atleidžiami nuo mokesčio už aplinkos teršimą kombinuotų, plastikinių, PET pakuočių atliekomis už tą pripildytų kombinuotų, plastikinių, PET pakuočių kiekį, kuris buvo perdirbtas. Norėdami pasinaudoti šia mokesčio lengvata, mokesčio mokėtojai Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka turi turėti dokumentus, patvirtinančius gaminių ir (ar) pakuočių atliekų naudojimo ir (ar) perdirbimo užduoties įvykdymą, kombinuotų, plastikinių, PET pakuočių atliekų perdirbimą.
TAR pastaba: 6 straipsnio 4 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ir vėlesnių mokestinių laikotarpių mokestį už aplinkos teršimą.
5. Mokesčio mokėtojai, turintys dokumentus, įrodančius, kad buvo deginamas biokuras, atleidžiami nuo mokesčio už aplinkos teršimą iš stacionariųjų taršos šaltinių už išmetamą į aplinkos orą leidime nustatytą teršalo kiekį, susidarantį naudojant biokurą.
6. Mokesčio mokėtojai atleidžiami nuo mokesčio už aplinkos teršimą daugkartinio naudojimo pakuočių atliekomis, kai įvykdo visą Lietuvos Respublikos aplinkos ministro nustatytą surinkimo ir daugkartinio naudojimo užduotį. Norėdami pasinaudoti šia mokesčio lengvata, mokesčio mokėtojai turi turėti dokumentus, patvirtinančius daugkartinių pakuočių surinkimą (susigrąžinimą) ir susigrąžintų daugkartinių pakuočių daugkartinį naudojimą.
7. Nuo mokesčio už aplinkos teršimą vienkartinių pakuočių atliekomis atleidžiami mokesčio mokėtojai, per mokestinį laikotarpį Lietuvos Respublikos vidaus rinkai tiekiantys ne daugiau kaip 0,5 tonos visų pripildytų vienkartinių pakuočių, kurioms netaikoma užstato už vienkartines pakuotes sistema, ir tvarkantys pakuočių ir pakuočių atliekų apskaitą aplinkos ministro nustatyta tvarka.
8. Nuo mokesčio už aplinkos teršimą sąvartyne šalinamomis atliekomis atleidžiami sąvartynų operatoriai už:
1) Neteko galios nuo 2026-07-01
2) šalintas pavojingųjų atliekų sąvartyne po pavojingųjų atliekų deginimo susidariusias pavojingąsias atliekas (dugno ir lakiuosius pelenus);
3) šalintas pavojingųjų atliekų sąvartyne cheminėmis medžiagomis užterštų teritorijų atliekas, kurių sąrašą tvirtina aplinkos ministras;
4) iki 2017 m. gruodžio 31 d. sąvartyne saugotas ir teisės aktų nustatyta tvarka pripažintas pašalintomis po mišrių komunalinių atliekų apdorojimo likusias netinkamas pakartotinai panaudoti ir perdirbti, tačiau energetinę vertę turinčias komunalines atliekas.
9. Po mišrių komunalinių atliekų apdorojimo likusios netinkamos pakartotinai panaudoti ir perdirbti, energetinę vertę turinčios atliekos, kurios iki 2020 m. gruodžio 31 d. buvo perduotos saugoti sąvartyne, tačiau teisės aktų nustatyta tvarka buvo pripažintos pašalintomis, apmokestinamos mokesčiu už aplinkos teršimą sąvartyne šalinamomis atliekomis, taikant tarifą, galiojusį šių atliekų perdavimo saugoti dieną.
TAR pastaba. 6 straipsnio redakcija nuo 2028-01-01:

### 98d2a47951e7
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 6

---

## Lietuvos Respublikos geležinkelių transporto eismo saugos įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymo sritis
1. Šis įstatymas nustato valstybės institucijų ir įstaigų teises ir pareigas įgyvendinant geležinkelių transporto eismo saugos politiką, geležinkelių transporto eismo saugos reikalavimus, geležinkelių infrastruktūros valdytojų, geležinkelio įmonių (vežėjų) ir kitų asmenų, kurie gali turėti įtakos geležinkelių sistemos saugiam eksploatavimui, teises ir pareigas užtikrinant eismo saugą.
2. Šio įstatymo tikslas – apsaugoti fizinių asmenų gyvybę, sveikatą ir turtą, gerinti geležinkelių transporto eismo sąlygas, taip pat mažinti neigiamą poveikį aplinkai ir užtikrinti bendrųjų geležinkelių transporto eismo saugos tikslų įgyvendinimą ir geležinkelių sistemos sąveikumą.
>>> 3. Šio įstatymo nuostatos, taikytinos geležinkelio įmonėms (vežėjams), mutandis mutandis taikomos kitoms įmonėms (juridiniams asmenims, kitoms organizacijoms, juridinių asmenų, kitų organizacijų filialams), kurios neįgijusios geležinkelio įmonės (vežėjo) licencijos naudojasi geležinkelių infrastruktūra, manevruodamos ir (ar) važiuodamos į geležinkelių infrastruktūros objektų statybos, remonto ir (ar) techninės priežiūros darbų atlikimo vietą ar iš jos.
4. Šio įstatymo, išskyrus 16^1 straipsnį, reikalavimai taikomi 1 435 mm ir 1 520 mm pločio vėžių Lietuvos Respublikos geležinkelių tinklui, o šio įstatymo 13 straipsnis taip pat taikomas ir kitokio negu 1 435 mm ir 1 520 mm pločio vėžių Lietuvos Respublikos geležinkelių tinklui.
5. Šio įstatymo nuostatos yra suderintos su šio įstatymo priede nurodytais Europos Sąjungos teisės aktais.

### xaf4f11bee4b
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: mutandis

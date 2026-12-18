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
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "other": "any OTHER broken reference, wrong number, contradiction or drafting mistake you notice in the text shown: article, copied words, what is wrong; empty if none", "more": ""}

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 11, 12, 45, 46, 47, 48, 53 IR 62 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
5 straipsnis. 47 straipsnio pakeitimas
1. Pakeisti 47 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Asmens, kuriam iki šio įstatymo įsigaliojimo buvo paskirta netekto darbingumo (invalidumo) pensija, įgytais apskaitos vienetais 2017 m. gruodžio 31 d. laikomas dydis, apskaičiuotas pagal formulę S1 · K + S2 · K, o jeigu asmeniui netekto darbingumo (invalidumo) pensija buvo mokama tik pagal draudžiamųjų pajamų koeficientą už laikotarpį iki 1994 metų, – pagal formulę S1 · K4 + S2 · K4; šiose formulėse:
1) S1 – iki netekto darbingumo pensijos skyrimo įgytas stažas;
>>> 2) S2 – asmeniui netekto darbingumo pensijos skyrimo metu į stažą įskaitytas trūkstamų iki senatvės pensijos amžiaus metų skaičius iki 2017 m. gruodžio 31 d.;
3) K – asmens draudžiamųjų pajamų koeficientas už laikotarpį nuo 1994 metų, pagal kurį pensija buvo mokama 2017 m. gruodį;
4) K4 – asmens draudžiamųjų pajamų koeficientas už laikotarpį iki 1994 metų, pagal kurį pensija buvo mokama 2017 m. gruodį.“
2. Pakeisti 47 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Jei asmuo iki netekto darbingumo pensijos paskyrimo pagal Lietuvos Respublikos pensijų sistemos reformos įstatymą (toliau – Pensijų sistemos reformos įstatymas) buvo pasirinkęs dalyvavimą pensijų kaupime, jam apskaičiuojamas iki šio įstatymo įsigaliojimo buvusia tvarka sumažintas dėl dalyvavimo kaupime asmens draudžiamųjų pajamų koeficientas k. Įgytų 2017 m. gruodžio 31 d. apskaitos vienetų skaičiumi šiuo atveju laikoma sandauga S1 · k + S2 · K (šio straipsnio 2 dalyje nurodytu atveju – S4 · K4 + S5 · k + S2 · K; jeigu asmuo yra įgijęs stažo iki 1994 metų, bet pensija 2017 m. gruodį buvo mokama tik pagal draudžiamųjų pajamų koeficientą už laikotarpį nuo 1994 metų, - sandauga S4 × K + S5 × k + S2 × K), o laikinųjų pensijos apskaitos vienetų skaičiumi – sandauga S5 · (K – k).“

### xbeb891ab3e0
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2018-06-28 | limit: 2017-12-31, adopted: 2018-06-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 11, 12, 45, 46, 47, 48, 53 IR 62 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
12 straipsnis. Likvidatoriaus įgaliojimai
1. Likvidatorius turi bendrovės valdybos teises ir pareigas. Jis atstovauja likviduojamai bendrovei teisme, santykiuose su valstybinėmis valdžios ir valdymo institucijomis, kitais juridiniais ir fiziniais asmenimis.
2. Bendrovės likvidatorius:
1) atlieka materialinių, finansinių vertybių inventorizaciją ir surašo jų priėmimo aktą, sudaro likvidavimo laikotarpio pradžios bendrovės finansinę atskaitomybę (likvidavimo balansą);
2) baigia vykdyti prievoles pagal anksčiau sudarytus sandorius ir sudaro naujus sandorius pagal savo kompetenciją;
3) baigia sandorius su bendrovės kreditoriais ir debitoriais;
4) paskirsto akcininkams likusį bendrovės turtą;
5) sudaro bendrovės likvidavimo aktą;
>>> 6) kreipiasi į Vertybinių popierių komisiją, kad ši išregistruotų akcijas (panaikintų akcijų įregistravimą), jei akcinė bendrovė likviduojama
7) perduoda likviduotos bendrovės dokumentus saugoti Archyvų įstatymo nustatyta tvarka
8) pateikia Lietuvos Respublikos įmonių rejestro tvarkytojui dokumentus, reikalingus likviduotą bendrovę išregistruoti iš Lietuvos Respublikos įmonių rejestro.
3. Jei bendrovės likvidavimas trunka keletą metų, po kiekvienų ūkinių metų pabaigos per 3 mėnesius likvidatorius sudaro metinę finansinę atskaitomybę ir likvidavimo ataskaitą. Su šiais dokumentais turi teisę susipažinti visi akcininkai ir tiesiogiai suinteresuoti tretieji asmenys.
4. Likvidatorius yra atsakingas bendrovei ir tretiesiems asmenims už nuostolius, kurie susidarė dėl jo kaltės.
5. Akcininkai, turintys akcijų, kurių nominali vertė sudaro ne mažiau kaip 1/10 įstatinio kapitalo, turi teisę kreiptis į teismą pakeisti likvidatorių.
III SKIRSNIS
BENDROVĖS BEI AKCININKŲ TEISĖS IR PAREIGOS

### 3bfbe8b1330c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos švietimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
43 straipsnis. Mokyklos veikla
1. Valstybinė ir savivaldybės mokykla yra viešasis juridinis asmuo, veikiantis kaip biudžetinė arba viešoji įstaiga. Ji savo veikloje vadovaujasi atitinkamai šiuo ir Liet […]
2. Mokykla savo veiklą pradeda įregistravus mokyklą Juridinių asmenų registro informacinėje sistemoje Lietuvos Respublikos civiliniame kodekse ir Juridinių asmenų registr […]
3. Mokykla veikia pagal nuostatus, įstatus, statutą (toliau – įstatai), mokyklos steigimo sandorį. Mokykla nusistato mokyklos bendruomenės narių elgesio normas, atsižvelg […]
4. Valstybinės ir savivaldybės mokyklos (išskyrus aukštąsias mokyklas) įstatai rengiami vadovaujantis švietimo, mokslo ir sporto ministro patvirtintais Nuostatų, įstatų a […]
5. Aukštosios mokyklos veiklą nustato jos statutas. Statutas rengiamas ir tvirtinamas Mokslo ir studijų įstatymo nustatyta tvarka.
6. Mokslo metų pradžią ir trukmę pagal priešmokyklinio ugdymo programą, bendrojo ugdymo programas, pirminio ir tęstinio profesinio mokymo programas nustato švietimo, moks […]
7. Mokykloje gali būti vykdomos tik Studijų, mokymo programų ir kvalifikacijų registro informacinėje sistemoje įregistruotos formaliojo švietimo programos.
8. Mokykla bendrojo ugdymo programas gali vykdyti, jeigu atitinka visus šiuos bendruosius kriterijus:
1) jos materialieji ištekliai atitinka švietimo, mokslo ir sporto ministro patvirtintus švietimo aprūpinimo standartus;
2) jos mokymosi aplinka ir ugdymo organizavimas joje atitinka higienos normas ir teisės aktų nustatytus mokinių saugos ir sveikatos reikalavimus, laiduoja švietimo progra […]
3) mokinių ugdymo(si) apskaitai ir kitai informacijai tvarkyti švietimo, mokslo ir sporto ministro nustatyta tvarka dienynai sudaromi elektroninių dienynų pagrindu;
4) jos vadovo, mokytojų ir švietimo pagalbos specialistų turimas išsilavinimas ir kvalifikacija atitinka šiame įstatyme ir švietimo, mokslo ir sporto ministro nustatytus  […]
5) joje vykdomų programų, išskyrus užsienio valstybių ir tarptautinių organizacijų bendrojo ugdymo programas, mokyklos ugdymo planas atitinka švietimo, mokslo ir sporto m […]
6) joje užtikrinamas mokymosi ir švietimo pagalbos teikimas pagal švietimo, mokslo ir sporto ministro nustatytas tvarkas;
7) mokinių skaičius valstybinės ar savivaldybės mokyklos klasėse atitinka leidžiamą mažiausią ir (arba) didžiausią mokinių skaičių, kurį, siekdama ugdymo kokybės, valstyb […]
8) ji užtikrina lygiavertes ir šiuolaikiškas kokybiško ugdymo(si) galimybes, lemiančias mokinių pasiekimų pažangą, – valstybinėje ar savivaldybės mokykloje mokinių skaiči […]
9. Specializuoto ugdymo krypties programas gali vykdyti dėl išskirtinių gabumų specialiųjų ugdymosi poreikių turintiems mokiniams skirta gimnazija, jeigu atitinka šio str […]
1) atrankos būdu, vadovaujantis švietimo, mokslo ir sporto ministro tvirtinamais priėmimo kriterijais ir mokyklos savininko teises ir pareigas įgyvendinančios institucijo […]
2) visų klasių mokiniai mokomi pagal specializuoto ugdymo krypties programas
10. Kadetų ugdymo programą savivaldybės ar valstybinė kadetų ugdymo gimnazija gali vykdyti, jeigu atitinka šio straipsnio 8 dalyje nustatytus bendruosius kriterijus ir ši […]
1) visų klasių mokiniai arba visų klasių mokiniai, išskyrus mokinius, kurie mokosi struktūriniame mokyklos padalinyje, kurio buveinė yra kitoje gyvenamojoje vietovėje nei […]
2) derindama su bendruoju ugdymu, organizuoja neformaliojo švietimo veiklas, susijusias su kadetų ugdymo programos vykdymu;
3) turi bent vieną jungtinės veiklos (partnerystės) ar asociacijos sutartį su Lietuvos Respublikoje veikiančiomis įstaigomis, organizacijomis, prisidedančiomis prie nacio […]
11. Nevalstybinė mokykla ugdymą gali grįsti švietimo, mokslo ir sporto ministro tvirtinama savitos pedagoginės sistemos samprata, kuri suprantama kaip ugdymo priemonių ir […]
1) savitos pedagoginės sistemos samprata grindžiamas ugdymas nevalstybinėje mokykloje dera su bendrosiomis ugdymo programomis, bendraisiais ugdymo planais ir yra gautas t […]
2) valstybinėje ar savivaldybės mokykloje įgyvendinami savitos pedagoginės sistemos sampratos elementai dera su bendrosiomis ugdymo programomis, bendraisiais ugdymo plana […]
3) atrankos būdu, vadovaujantis švietimo, mokslo ir sporto ministro tvirtinamais priėmimo kriterijais ir mokyklos savininko teises ir pareigas įgyvendinančios institucijo […]
12. Mokykla, skirta mokiniams, dėl įgimtų ar įgytų sutrikimų turintiems specialiųjų ugdymosi poreikių, bendrojo ugdymo programas gali vykdyti, jeigu atitinka šio straipsn […]
1) visų mokinių specialieji ugdymosi poreikiai yra įvertinti pedagoginės psichologinės tarnybos;
2) visiems mokiniams nustatyti dideli ar labai dideli specialieji ugdymosi poreikiai
13. Šio straipsnio 9, 10 ir 12 dalyse nurodytos mokyklos, jeigu jos yra skirtos šalies (regiono) mokiniams, turi atitikti šiuos papildomus kriterijus:
1) priima mokinius iš šalies (regiono) teritorijos;
2) turi mokyklos bendrabutį arba turi galimybę mokinius apgyvendinti bendrabutyje, arba užtikrina jų vežimą į mokyklą ir atgal;
3) šio straipsnio 9 ir 12 dalyse nurodytų mokyklų steigimo, reorganizavimo, likvidavimo, pertvarkymo ir struktūros pertvarkos plano projektas suderintas su švietimo, moks […]
14. Mokykla bendrojo ugdymo programas nevalstybine kalba gali vykdyti, jeigu atitinka papildomą valstybinės kalbos mokymo pagal švietimo, mokslo ir sporto ministro tvirti […]
15. Šio straipsnio 8–14 dalyse nurodytų kriterijų kiekybinės ir kokybinės reikšmės nustatomos Vyriausybės patvirtintose Mokyklų, vykdančių formaliojo švietimo programas,  […]
16. Jeigu mokykla, atlikus jos veiklos išorinį vertinimą, bendradarbiaudama su mokyklos savininko teises ir pareigas įgyvendinančia institucija (dalyvių susirinkimu) ir g […]
17. Mokykla (išskyrus aukštąją mokyklą) ar kitas švietimo teikėjas mokinių priėmimą ir mokymą pradeda tik gavę licenciją ir (ar) rašytinį sutikimą, jeigu jie yra privalom […]
18. Valstybinė ir savivaldybės formaliojo švietimo mokykla savininko teises ir pareigas įgyvendinančios institucijos (dalyvių susirinkimo), kitos formaliojo švietimo moky […]
19. Mokykla gali:
1) savininko teises ir pareigas įgyvendinančios institucijos (dalyvių susirinkimo) (valstybinės ir savivaldybės mokyklos), savininko (dalyvių susirinkimo) (kitų mokyklų)  […]
2) savininko teises ir pareigas įgyvendinančios institucijos (dalyvių susirinkimo) (valstybinės ir savivaldybės mokyklos), savininko (dalyvių susirinkimo) (kitų mokyklų)  […]
3) įstatymų nustatyta tvarka jungtis į asociacijas;
4) nustatyti teikiamų švietimo ar papildomų paslaugų kainas, įkainius ir tarifus tais atvejais, kai šio bei kitų įstatymų nustatyta tvarka jų nenustato Vyriausybė arba sa […]
5) švietimo, mokslo ir sporto ministro nustatyta tvarka vykdyti šalies ir tarptautinius švietimo projektus;
6) verstis mokyklos įstatuose leista ūkine komercine veikla, jeigu tai neprieštarauja įstatymams;
7) turėti kitų šio įstatymo nenustatytų teisių ir pareigų, jeigu jos neprieštarauja įstatymams;
9) įvertinus mokyklos tarybos siūlymus, nustatyti mokinių asmeninių mobiliųjų telefonų ir kitų galinių įrenginių naudojimo ikimokyklinio ugdymo ar bendrojo ugdymo mokyklo […]
20. Mokykla privalo:
1) užtikrinti kokybišką švietimo programų vykdymą;
2) sukurti ir palaikyti sveiką ir saugią aplinką, sudarančią palankias galimybes ugdyti ir mokytis;
3) sudaryti mokymo sutartis ir vykdyti jose numatytus įsipareigojimus;
4) tobulinti veiklą, stiprindama veiklos įsivertinimą;
5) sudaryti galimybes mokiniams dalyvauti švietimo, mokslo ir sporto ministro nustatytus kokybės kriterijus atitinkančiose, socialines ir emocines kompetencijas ugdančios […]
6) dalyvauti nacionaliniuose ir tarptautiniuose mokinių pasiekimų tyrimuose ir patikrinimuose, kurie organizuojami švietimo, mokslo ir sporto ministro nustatyta tvarka;
7) tą pačią dieną informuoti tėvus (globėjus, rūpintojus) apie mokinio, kuris mokosi pagal bendrojo ugdymo programas, neatvykimą į mokyklą ar pamoką, jeigu tėvai (globėja […]
8) informuoti Valstybės vaiko teisių apsaugos ir įvaikinimo tarnybą prie Socialinės apsaugos ir darbo ministerijos apie atvejus, kai mokinio tėvai (globėjai, rūpintojai)  […]
21. Mokyklos Vaiko gerovės komisijos paskirtis – rūpintis mokiniui saugia ir palankia ugdymo aplinka. Mokyklos Vaiko gerovės komisijos funkcijas, sudarymo ir jos darbo or […]
22. Mokykloje gali veikti mokinių ir jaunimo organizacijos, kurios skatina mokinių dorinį, tautinį, pilietinį sąmoningumą, patriotizmą, puoselėja kultūrinę ir socialinę b […]
23. Mokykloje veikiančioms mokinių ir jaunimo organizacijoms sudaromos palankios veiklos sąlygos. Šias organizacijas gali finansuoti ir kitais būdais jų veiklą skatinti v […]

### 1c51e9366c1c
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos švietimo įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
17 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 35 straipsnio pakeitimas
1. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 35 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Teisę gauti našlių ir našlaičių pensiją turi šio įstatymo 36 ir 38 straipsniuose nurodyti mirusiojo (paskelbto mirusiu) asmens sutuoktinis ir vaikai (įvaikiai), jeigu asmuo mirties (paskelbimo mirusiu) dieną atitiko šias sąlygas:
1) buvo įgijęs teisę gauti netekto darbingumo (invalidumo) pensiją ar senatvės pensiją (atsižvelgiant į mirusiojo (paskelbto mirusiu) amžių) arba gavo vieną iš šių pensijų;
>>> 2) minimalųjį stažą atitinkamos rūšies pensijai gauti mirusysis (paskelbtas mirusiu) įgijo dirbdamas Lietuvos, Europos Sąjungos ar Europos ekonominės erdvės susitarimą pasirašiusių valstybių narių įmonėse, įstaigose ar organizacijose (išskyrus asmenis, iki mirties (paskelbimo mirusiu) dienos gavusius netekto darbingumo (invalidumo) ar senatvės pensiją, paskirtą ir (ar) mokėtą pagal Pensijų įstatymą ar pagal pensijų įstatymus, galiojusius Lietuvos Respublikoje iki 1994 m. gruodžio 31 d., bei reabilituotus politinius kalinius ir tremtinius, kurie dalį stažo įgijo kalinimo metu ar tremtyje ir kuriems sąlyga įgyti minimalųjį stažą dirbant Lietuvos, Europos Sąjungos ar Europos ekonominės erdvės susitarimą pasirašiusių valstybių narių įmonėse, įstaigose ar organizacijose netaikoma).“
2. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 35 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Šio įstatymo nustatyta tvarka našlių ar našlaičių pensija skiriama asmenims, gyvenantiems valstybėse, kuriose jiems netaikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo, taip pat mirus asmeniui (asmenį paskelbus mirusiu), nurodytam šio įstatymo 3 straipsnio 1 dalies 4 punkte, jeigu mirusysis (paskelbtas mirusiu) buvo įgijęs ne mažesnį kaip minimalųjį stažą atitinkamos rūšies pensijai gauti (atsižvelgiant į asmens amžių mirties (paskelbimo mirusiu) dieną) dirbdamas Lietuvos įmonėse arba buvo reabilituotas politinis kalinys ar tremtinys, dalį stažo įgijęs kalinimo metu ar tremtyje.“

### xec7c33b2b02
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos teisėkūros pagrindų įstatymas
Citing article, whole:
6 straipsnis. Teisės aktų registras
1. Teisės aktų registro informacinė sistema skirta šio straipsnio 2 dalyje nurodytiems Teisės aktų registro objektams registruoti, skelbti ir jų duomenims tvarkyti.
2. Teisės aktų registro informacinėje sistemoje registruojami šie Teisės aktų registro objektai:
1) Konstitucija;
2) konstituciniai įstatymai;
3) kiti įstatymai;
4) Seimo statutas;
5) Seimo nutarimai;
6) kiti Seimo priimti teisės aktai;
7) Lietuvos Respublikos tarptautinės sutartys, išskyrus Europos Sąjungos ir Lietuvos Respublikos, kaip Europos Sąjungos valstybės narės, atstovaujančių vienai tarptautinės sutarties šaliai, tarptautines sutartis, kurios lietuvių kalba skelbiamos Europos Sąjungos oficialiajame leidinyje, Lietuvos Respublikos ar Lietuvos Respublikos Vyriausybės vardu sudaromi susitarimai, kurie nėra tarptautinės sutartys ir kuriuos skelbti Teisės aktų registro informacinėje sistemoje privaloma pagal teisės aktus, ir Lietuvos Respublikos užsienio reikalų ministerijos teikiami pranešimai dėl visų Lietuvos Respublikos tarptautinių sutarčių įsigaliojimo, galiojimo, pakeitimo, laikino taikymo, sustabdymo, nutraukimo, prieštaravimo sutarties pakeitimui ar išlygoms;
8) Respublikos Prezidento dekretai ir potvarkiai;
9) Vyriausybės nutarimai, sprendimai ir rezoliucijos;
10) Konstitucinio Teismo reglamentas;
11) ministrų, Vyriausybės įstaigų, kitų valstybės institucijų ir įstaigų vadovų ir kolegialių institucijų norminiai teisės aktai;
12) Ministro Pirmininko potvarkiai;
13) Seimo Pirmininko potvarkiai;
14) Seimo valdybos sprendimai;
15) Lietuvos banko norminiai teisės aktai;
16) savivaldybės institucijų norminiai teisės aktai, savivaldybės privatizavimo komisijos sprendimai, taip pat savivaldybės institucijų priimti teisės taikymo aktai, kuriuos skelbti Teisės aktų registro informacinėje sistemoje privaloma pagal teisės aktus;
17) įgaliotų atlikti viešąjį administravimą asociacijų, valstybės ar savivaldybės įmonių, viešųjų įstaigų, bendrovių, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdymo organų ir regionų plėtros tarybų kolegijų priimti norminiai teisės aktai. Kitų asociacijų, valstybės ar savivaldybės įmonių, viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdymo organų priimti teisės aktai Teisės aktų registro objektais yra tik tais atvejais, kai šiuos teisės aktus skelbti Teisės aktų registro informacinėje sistemoje privaloma pagal teisės aktus;
18) ministrų, Vyriausybės įstaigų, kitų valstybės ir savivaldybių institucijų ir įstaigų vadovų ir kolegialių institucijų, taip pat Lietuvos banko valdybos ar valdybos pirmininko, teisės aktų nustatyta tvarka įgaliotų atlikti viešąjį administravimą asociacijų, valstybės ar savivaldybės įmonių, viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdymo organų ir regionų plėtros tarybų kolegijų priimti teisės taikymo aktai, kuriuos skelbti Teisės aktų registro informacinėje sistemoje privaloma pagal teisės aktus;
>>> 19) Konstitucinio Teismo nutarimai ir sprendimai dėl Konstitucinio Teismo nutarimo išaiškinimo, taip pat Konstitucinio Teismo pirmininko pranešimai dėl ginčijamo akto galiojimo sustabdymo ir dėl sustabdyto akto galiojimo atnaujinimo;
20) Lietuvos Aukščiausiojo Teismo ir Lietuvos vyriausiojo administracinio teismo sprendimai, nutartys, nutarimai, taip pat įsiteisėję Regionų administracinio teismo sprendimai dėl norminių administracinių aktų teisėtumo ir Lietuvos Respublikos pilietybės netekimo.
3. Detalūs šio straipsnio 2 dalyje nurodytus registro objektus apibūdinančių duomenų rinkinius sudarantys duomenys (toliau – Teisės aktų registro duomenys) nurodomi Teisės aktų registro informacinės sistemos nuostatuose.
4. Teisės aktų registro informacinės sistemos valdytoja ir duomenų, išskyrus šio straipsnio 5 dalyje nurodytus duomenis, valdytoja yra Seimo kanceliarija. Teisės aktų registro duomenis teikiantys subjektai atsako už teikiamų duomenų tikslumą ir vertinimą, ar šie duomenys gali ir turi būti skelbiami. Seimo kanceliarija į Teisės aktų registro informacinę sistemą įrašo, joje skelbia ir tvarko tokius duomenis, kokius pateikia šio registro duomenis teikiantys subjektai.
5. Seimo kanceliarija kartu su Teisės aktų registro duomenis teikiančiais subjektais yra ir bendri Teisės aktų registro duomenis sudarančių asmens duomenų valdytojai, atsakingi už Reglamente (ES) 2016/679 nustatytų pareigų laikymąsi, kiek tai susiję su asmens duomenų tvarkymu. Teisės aktų registro duomenis teikiantys subjektai atsako už jų Teisės aktų registro informacinei sistemai teikiamų asmens duomenų tikslumą ir vertinimą, ar šie duomenys gali ir turi būti skelbiami, o Seimo kanceliarija – už jai pateiktų Teisės aktų registro duomenis sudarančių asmens duomenų tinkamą tvarkymą Teisės aktų registro informacinėje sistemoje. Bendrų asmens duomenų valdytojų pareigos, funkcijos ir atsakomybė duomenų subjektų atžvilgiu apibrėžiamos Teisės aktų registro informacinės sistemos nuostatuose ir papildomai gali būti nustatomos bendrų asmens duomenų valdytojų tarpusavio susitarimuose. Šios ir kitos Reglamente (ES) 2016/679 įtvirtintos bendrų asmens duomenų valdytojų pareigos įgyvendinamos jiems bendradarbiaujant.
6. Suvestinė teisės akto redakcija, o kai viename teisės akte numatytas skirtingas tam tikrų keičiamo teisės akto nuostatų įsigaliojimas – atitinkamos kelios suvestinės teisės akto redakcijos Teisės aktų registro informacinėje sistemoje paskelbiama (paskelbiamos) ne vėliau kaip per 5 darbo dienas nuo teisės akto, kuriuo keičiamas ar papildomas teisės aktas ir kuris įsigalioja iš karto jį paskelbus, paskelbimo dienos arba ne vėliau kaip per 10 darbo dienų nuo teisės akto, kuriuo keičiamas ar papildomas teisės aktas ir kuriame numatyta jo paties įsigaliojimo atidėjimo data, paskelbimo dienos, tačiau ne vėliau kaip per 5 darbo dienas nuo šio teisės akto, kuriuo keičiamas ar papildomas teisės aktas, arba atskirų jo nuostatų įsigaliojimo dienos. Seimo kanceliarija, kaip Teisės aktų registro duomenų tvarkytoja, atsako už tinkamą suvestinės teisės akto redakcijos parengimą ir paskelbimą. Suvestinė teisės akto redakcija nerengiama, kai tai padaryti techniškai neįmanoma, nes teisės aktas parengtas nesilaikant teisingumo ministro tvirtinamų teisės aktų projektų rengimo rekomendacijų. Apie tokius atvejus pranešama teisės aktą pateikusiam Teisės aktų registro duomenų teikėjui ir pažymima Teisės aktų registro informacinėje sistemoje prie paskelbto teisės akto.
7. Teisės aktų registro informacinėje sistemoje turi būti nuorodos į Teisės aktų informacinėje sistemoje paskelbtus teisės akto pakeitimo ar pripažinimo netekusiu galios projektus.

### e7a3b029a1b3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

---

## Lietuvos Respublikos Aukščiausiosios Tarybos Pirmininko teisinio statuso įstatymas
Citing article, whole:
2 straipsnis. Lietuvos valstybės vadovas
>>> 1. Lietuvos Respublikos Aukščiausiosios Tarybos Pirmininkas, pagal 1990 m. kovo 11 d. patvirtintą Lietuvos Respublikos Laikinąjį Pagrindinį Įstatymą būdamas aukščiausiuoju Lietuvos Respublikos pareigūnu, nuo 1990 m. kovo 11 d. iki 1992 m. lapkričio 25 d. turėjo ir vykdė konstitucinius valstybės vadovo įgaliojimus.
2. Lietuvos Respublikos Aukščiausiosios Tarybos Pirmininkas nuo 1990 m. kovo 11 d. buvo atkurtos nepriklausomos Lietuvos valstybės vadovas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x050c039e02d
Tool says: a time limit has passed.
Details: terminas 1992-11-25 ankstesnis už priėmimo datą 2022-06-30 | limit: 1992-11-25, adopted: 2022-06-30
Adopted / register number of the citing law: Lietuvos Respublikos Aukščiausiosios Tarybos Pirmininko teisinio statuso įstatymas

---

## Dėl 1938 metų gegužės 12 dienos Lietuvos Konstitucijos galiojimo atstatymo
Citing article, whole:
>>> Lietuvos Konstitucijos galiojimo atstatymas pats savaime neatkuria Lietuvos Respublikoje iki 1940 m. birželio 15 d. veikusių įstatymų.

### x53390c924b2
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1990-03-11 | limit: 1940-06-15, adopted: 1990-03-11
Adopted / register number of the citing law: Dėl 1938 metų gegužės 12 dienos Lietuvos Konstitucijos galiojimo atstatymo

---

## Lietuvos Respublikos žmonių užkrečiamųjų ligų profilaktikos ir kontrolės įstatymo įgyvendinimo įstatymas
Citing article, whole:
2 straipsnis. Teisės aktai, kuriuos turi parengti ir priimti Sveikatos apsaugos ministerija
1. Sveikatos apsaugos ministerija turi parengti ir priimti:
iki 1998 m. sausio 1 d.:
1) epidemiologinio monitoringo, epidemiologinės analizės ir prognozės tvarką;
2) karantino režimo kontrolės tvarką ir riboto karantino režimo priemonių, kurių išlaidos nėra atlyginamos iš valstybės biudžeto, kainas ir mokėjimo už jas tvarką;
3) privalomojo profilaktinio aplinkos nukenksminimo tvarką;
4) privalomojo aplinkos nukenksminimo pavojingų ir ypač pavojingų užkrečiamųjų ligų židiniuose tvarką;
iki 1997 m. liepos 1 d.:
5)privalomojo epidemiologinio registravimo objektų sąrašus ir privalomojo epidemiologinio registravimo tvarką;
6) užkrečiamųjų ligų epidemiologinės diagnostikos tvarką;
7) informacijos apie privalomojo epidemiologinio registravimo objektus perdavimo tvarką;
8) sąrašą pavojingų ir ypač pavojingų užkrečiamųjų ligų, kuriomis sergantys ar įtariami sergantys asmenys, turėję kontaktą asmenys, šių ligų sukėlėjų nešiotojai turi būti hospitalizuojami, izoliuojami bei tiriami ir (ar) gydomi privalomai;
9) priverstinio hospitalizavimo, izoliavimo, ištyrimo ir gydymo nuo užkrečiamųjų ligų organizavimo tvarką;
10) imunoprofilaktikos ir chemoprofilaktikos tvarką;
11) sąrašą pavojingų ir ypač pavojingų užkrečiamųjų ligų, dėl kurių asmenims, įtariamiems sergantiems, susirgusiems šiomis ligomis, šių ligų sukėlėjų nešiotojams iki bendrosios praktikos gydytojo leidimo tęsti atitinkamą darbą neleidžiama;
12) nustatyti lėšų rezervo, skirto užkrečiamųjų ligų protrūkių profilaktikai ir jų pasekmių pašalinimui, naudojimo tvarką;
>>> 13) teisės aktus dėl Valstybinės visuomenės sveikatos priežiūros tarnybos prie Sveikatos apsaugos ministerijos Respublikinio imunoprofilaktikos centro, kitų šios tarnybos įstaigų ir jų padalinių, vykdančių užkrečiamųjų ligų profilaktiką ir kontrolę, reorganizavimo į šios tarnybos Respublikinį užkrečiamųjų ligų profilaktikos ir kontrolės centrą, taip pat dėl jo etatų patvirtinimo ir šio centro išlaikymo.
2. Nustatyti, kad iki Vyriausybė priims šio įstatymo 1 straipsnyje nurodytus teisės aktus, galioja atitinkami Sveikatos apsaugos ministerijos teisės aktai.

### f3afb49a1a23
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinė visuomenės sveikatos priežiūros tarnyba prie Sveikatos apsaugos ministerijos“, kuri paskutinį teisės aktą registre priėmė 2012-05-25
Register: „Valstybinė visuomenės sveikatos priežiūros tarnyba prie Sveikatos apsaugos ministerijos“ adopted 162 acts, the first 2000-11-09, the last 2012-05-25.
Adopted / register number of the citing law: Lietuvos Respublikos žmonių užkrečiamųjų ligų profilaktikos ir kontrolės įstatymo įgyvendinimo įstatymas

---

## LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIP
Citing article, whole:
10 straipsnis. Įstatymo įsigaliojimas, taikymas ir įgyvendinimas
1. Šis įstatymas, išskyrus šio straipsnio 7 dalį, įsigalioja 2024 m. sausio 1 d.
2. Iki šio įstatymo įsigaliojimo dienos pradėti rengti teritorijų planavimo dokumentai, žemės valdos projektai, įstatymų, Lietuvos Respublikos Vyriausybės ar Vyriausybės įgaliotos institucijos nustatyta tvarka Vyriausybės, įstatymų ar Vyriausybės įgaliotos institucijos tvirtinami planai, žemėlapiai ir (ar) schemos (nerengiant teritorijų planavimo dokumento ar žemės valdos projekto), statinių ir kitos veiklos projektai, poveikio visuomenės sveikatai vertinimo, poveikio aplinkai vertinimo dokumentai baigiami rengti vadovaujantis iki šio įstatymo įsigaliojimo dienos galiojusiu Specialiųjų žemės naudojimo sąlygų įstatyme nustatytu teisiniu reguliavimu.
3. Šio įstatymo 8 ir 9 straipsniais keičiamos Specialiųjų žemės naudojimo sąlygų įstatymo 2 ir 4 priedų nuostatos taikomos, kai dokumentai, kuriuose nustatoma sanitarinės apsaugos zona, pradedami rengti po šio įstatymo įsigaliojimo dienos.
4. Iki šio įstatymo įsigaliojimo dienos Nekilnojamojo turto registre įregistruotos sanitarinės apsaugos zonos, nustatytos dėl ūkinės ir (ar) kitokios veiklos, dėl kurios pagal šiuo įstatymu keičiamas Specialiųjų žemės naudojimo sąlygų įstatymo nuostatas sanitarinės apsaugos zonos nustatyti nereikia, lieka įregistruotos Nekilnojamojo turto registre ir jose taikomos Specialiųjų žemės naudojimo sąlygų įstatymo 53 straipsnio atitinkamai 1 arba 1^1 dalyse nustatytos specialiosios žemės naudojimo sąlygos, jeigu Specialiųjų žemės naudojimo sąlygų įstatymo 12 straipsnio 3 dalyje nurodyti asmenys šiame straipsnyje nustatytomis sąlygomis Nekilnojamojo turto registro tvarkytojui nepateikia prašymo išregistruoti šią sanitarinės apsaugos zoną.
5. Jeigu sanitarinės apsaugos zona, kurios pagal šio įstatymo nuostatas nustatyti nereikia, nustatyta, bet neįregistruota Nekilnojamojo turto registre iki šio įstatymo įsigaliojimo dienos, Nekilnojamojo turto registro tvarkytojui Specialiųjų žemės naudojimo sąlygų įstatyme nustatytomis sąlygomis gali būti pateikiamas Specialiųjų žemės naudojimo sąlygų įstatymo 9 straipsnyje nurodytas prašymas įregistruoti šią sanitarinės apsaugos zoną arba automatiniu būdu elektroninėmis priemonėmis gali būti perduodami įregistruoti reikalingi duomenys.
>>> 6. Jeigu iki šio įstatymo įsigaliojimo dienos Specialiųjų žemės naudojimo sąlygų įstatyme nurodytos teritorijos nustatytos Specialiųjų žemės naudojimo sąlygų įstatymo 141 straipsnio 3 dalyje nurodyta tvarka dėl ūkinės ir (ar) kitokios veiklos, kuriai statybą leidžiantys dokumentai buvo išduoti, projektai, kuriems įstatymų nustatytais atvejais tokie dokumentai neišduodami, buvo suderinti ir (ar) ši veikla buvo pradėta vykdyti iki 1992 m. gegužės 11 d., asmenys, turintys teisę į kompensacijas, apie teisę kreiptis į konkretų subjektą dėl kompensacijos sumokėjimo iki 2024 m. gegužės 1 d. informuojami Specialiųjų žemės naudojimo sąlygų įstatymo 11 straipsnio 2–4 dalyse nustatyta tvarka. Ūkinei ir (ar) kitokiai veiklai, dėl kurios turi būti nustatytos Specialiųjų žemės naudojimo sąlygų įstatymo 141 straipsnio 3 dalyje nurodytos teritorijos, Specialiųjų žemės naudojimo sąlygų įstatymo 143 straipsnyje išdėstyto Specialiųjų žemės naudojimo sąlygų įstatymo 10 straipsnio 2 dalies nuostatos netaikomos iki 2026 m. gruodžio 31 d.
7. Vyriausybė iki 2023 m. gruodžio 31 d. priima šio įstatymo įgyvendinamąjį teisės aktą.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x1dd2196deeb
Tool says: a time limit has passed.
Details: terminas 1992-05-11 ankstesnis už priėmimo datą 2023-12-12 | limit: 1992-05-11, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

---

## Lietuvos Respublikos anglies dioksido geologinio saugojimo įstatymas
Citing article, whole:
6 straipsnis. Leidimas saugoti CO2
1. Saugyklas gali eksploatuoti veiklos vykdytojas, nustatyta tvarka gavęs Lietuvos geologijos tarnybos išduotą leidimą saugoti CO2. Leidimas saugoti CO2 išduodamas konkurso būdu, išskyrus šio straipsnio 2 ir 5 dalyse nustatytas išimtis. Konkursą gauti leidimą saugoti CO2 Vyriausybės nustatyta tvarka inicijuoja asmenys, pageidaujantys gauti leidimą saugoti CO2, arba Lietuvos geologijos tarnyba.
>>> 2. Leidimas saugoti CO2 išduodamas be konkurso, jeigu Vyriausybės nustatyta tvarka paskelbtas konkursas gauti leidimą saugoti CO2 du kartus neįvyko, nes nebuvo gauta prašymų arba visi prašymus pateikę asmenys neatitiko šio straipsnio [[6 dalyje]] ir 7 straipsnio 1 dalyje nustatytų reikalavimų. Asmuo, pageidaujantis gauti leidimą saugoti CO2, Vyriausybės nustatyta tvarka pateikia prašymą Lietuvos geologijos tarnybai. Lietuvos geologijos tarnyba, gavusi asmens, pageidaujančio gauti leidimą saugoti CO2, prašymą, apie tai paskelbia savo interneto svetainėje ir nurodo terminą, iki kada galima teikti prašymus dėl leidimo saugoti CO2 išdavimo. Terminas prašymams dėl leidimo saugoti CO2 išdavimo turi būti ne trumpesnis kaip 30 kalendorinių dienų nuo skelbimo Lietuvos geologijos tarnybos interneto svetainėje paskelbimo dienos. Jeigu Lietuvos geologijos tarnyba vienu metu gauna kelis prašymus dėl leidimo saugoti CO2 išdavimo, leidimas saugoti CO2 išduodamas konkurso būdu. Vienu metu gautais prašymais laikomi prašymai, kurie pateikiami per Lietuvos geologijos tarnybos nustatytą terminą, skaičiuojamą nuo paskelbimo apie pirmo prašymo gavimą dienos.
3. Leidimas saugoti CO2 vienoje saugykloje išduodamas tik vienam veiklos vykdytojui.
4. Draudžiama saugyklos kompleksą naudoti ne pagal leidime saugoti CO2 nurodytą paskirtį.
5. Pirmumo teisę gauti leidimą saugoti CO2 be konkurso turi leidimo žvalgyti tą saugyklą turėtojas, jeigu leidime žvalgyti nurodytos saugyklos žvalgyba užbaigta, visos leidime žvalgyti nustatytos sąlygos yra įvykdytos ir prašymas dėl leidimo saugoti CO2 išdavimo pateiktas leidimo žvalgyti galiojimo laikotarpiu.
6. Konkurso gauti leidimą saugoti CO2 metu atrinktas galimas veiklos vykdytojas arba šio straipsnio 5 dalyje nurodytas pirmumo teisės turėtojas, arba šio straipsnio 2 dalyje nustatyta tvarka prašymą pateikęs asmuo Lietuvos geologijos tarnybai pateikia įrodymus, pagrindžiančius, kad šie asmenys veiklos vykdymo laikotarpiu turės finansinę garantiją arba kitą Vyriausybės nustatytą lygiavertį dokumentą (toliau – finansinė garantija), kuris galios ir bus taikomas prieš CO2 suleidimo pradžią, ir prašyme dėl leidimo saugoti CO2 išdavimo nurodo visą CO2 kiekį, kuris bus suleidžiamas ir saugomas, šaltinius ir transportavimo būdus, CO2 srautų sudėtį, CO2 suleidimo spartą ir slėgį, CO2 suleidimo įrenginių vietą ir informaciją apie planuojamos ūkinės veiklos poveikio aplinkai vertinimo procedūrų, nurodytų Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme (toliau – Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymas), atlikimą. Prie prašymo dėl leidimo saugoti CO2 išdavimo pridedami šie dokumentai:
1) techninę kvalifikaciją patvirtinantys dokumentai;
2) saugyklos, saugyklos komplekso aprašymas, numatomas saugyklos saugumo įvertinimas;
3) didelių pažeidimų prevencijos priemonių aprašymo plano projektas;
4) siūlomas stebėsenos plano projektas;
5) pažeidimų šalinimo priemonių planas, nurodytas šio įstatymo 11 straipsnio 1 dalyje;
6) laikotarpio po uždarymo laikinasis veiksmų planas, nurodytas šio įstatymo 12 straipsnio 3 dalyje.
7. Konkurso gauti leidimą saugoti CO2 skelbimo tvarką nustato Vyriausybė ar jos įgaliota institucija.
8. Už leidimo saugoti CO2 išdavimą ir atnaujinimą imama valstybės rinkliava.

### 8c3a9c563d8a
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 6 str. 2 d. siunčia į 6 str. 6 d., o 6 str. 6 d. ( anglies dioksido geologinio saugojimo įstatymas) siunčia atgal į 6 str. 2 d.
Reference: „6 dalyje“ at 6 str. 2 d.
The other provision (6 str. 6 d.): Konkurso gauti leidimą saugoti CO2 metu atrinktas galimas veiklos vykdytojas arba šio straipsnio 5 dalyje nurodytas pirmumo teisės turėtojas, arba šio straipsnio 2 dalyje nustatyta tvarka prašymą pateikęs asmuo Lietuvos geologijos tarnybai pateikia įrodymus, pagrindžiančius, kad šie asmenys veiklos vykdymo laikotarpiu turės finansinę garantiją arba kitą Vyriausybės nustatytą lygiavertį dokumentą (toliau – finansinė garantija), kuris galios ir bus taikomas prieš CO2 suleidimo pradžią, ir prašyme 
Adopted / register number of the citing law: Lietuvos Respublikos anglies dioksido geologinio saugojimo įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
3 straipsnis. Steigėjai
1. Bendrovės steigėjai yra fiziniai ir juridiniai asmenys, šio įstatymo nustatyta tvarka sudarę bendrovės steigimo sutartį (aktą). Bendrovės steigėjais gali būti Lietuvos Respublikos ir kitų valstybių fiziniai bei juridiniai asmenys. Steigėjų skaičius neribojamas. Kiekvienas bendrovės steigėjas turi būti jos akcininkas. Jeigu bent vienas bendrovės steigėjas (investuotojas) yra užsienio asmuo, tai bendrovei taikomi ir užsienio investicijas reglamentuojantys Lietuvos Respublikos įstatymai.
2. Jeigu bendrovę steigia vienas asmuo, vietoj steigimo sutarties rengiamas bendrovės steigimo aktas, kuriam taikomi steigimo sutarties reikalavimai.
3. Steigėjai sudaro bendrovės steigimo sutartį. Steigimo sutartyje turi būti nurodyta:
1) steigėjai (vardai, pavardės, juridinių asmenų pavadinimai) ir jų adresai;
2) bendrovės pavadinimas;
3) bendrovės steigimo būdas;
4) steigėjų teisės ir pareigos steigiant bendrovę bei atsakomybė už įsipareigojimų nevykdymą;
5) kiekvieno steigėjo įsigyjamų akcijų skaičius;
6) akcijų nominali vertė, emisijos kaina, platinimo tvarka ir terminai;
7) steigimo kaštų kompensavimas ir atlyginimas už steigimą;
8) ginčų tarp steigėjų sprendimo tvarka;
9) steigėjai, kurie gali atstovauti bendrovei.
Sutartį pasirašo visi steigėjai arba jų įgalioti asmenys. Jeigu bent vienas steigėjas yra fizinis asmuo, sutartis turi būti patvirtinta notaro. Jeigu visi steigėjai yra juridiniai asmenys arba įmonės, jų vadovo arba įgalioto asmens parašas tvirtinamas antspaudu. Neturinčiam antspaudo užsienio juridiniam asmeniui taikoma fiziniams asmenims nustatyta tvarka.
Bendrovės steigimo sutartis yra viešas dokumentas.
4. Bendrovės steigimo sutartis arba aktas, sudaryti šio įstatymo nustatyta tvarka, suteikia teisę atidaryti kaupimo sąskaitą Lietuvos Respublikoje įregistruotame banke.
>>> 5. Bendrovės steigėjai, sudarę steigimo sutartį, parengia bendrovės įstatus ir išplatina akcijas. Akcinės bendrovės steigėjai turi teisę platinti akcijas tik įregistravę įstatus Lietuvos Respublikos įmonių rejestro įstatymo nustatyta tvarka ir akcijų emisiją Vertybinių popierių komisijoje.
6. Iki steigiamojo akcininkų susirinkimo steigimo sutartyje nurodyti asmenys turi teisę sudaryti steigiamos bendrovės vardu sandorius. Šie sandoriai bendrovei sukuria prievoles po to, kai steigiamasis akcininkų susirinkimas juos patvirtina. Jeigu susirinkimas šių sandorių nepatvirtina, tai už prievoles, pagrįstas šiais sandoriais, steigėjai atsako solidariai, o kiti steigimo sutartyje nurodyti asmenys – individualiai. Steigėjui pasiūlius, akcininkų susirinkimas gali perkelti bendrovei prievoles, sukurtas sandoriais, kuriuos steigėjas sudarė savo vardu.
7. Akcininkai turi teisę reikalauti, kad steigėjai atlygintų nuostolius, padarytus iki bendrovės įregistravimo dienos dėl pareigų nevykdymo, nesąžiningo bendrovės steigimo reikalų tvarkymo, išskyrus atvejus, kai žala padaryta dėl normalios gamybinės ar ūkinės rizikos. Ginčai dėl nuostolių atlyginimo sprendžiami teismo.
8. Steigėjai per 7 dienas nuo steigiamojo akcininkų susirinkimo dienos privalo perduoti bendrovės turtą ir dokumentus valdybai (jeigu jos nėra – administracijos vadovui) surašydami perdavimo-priėmimo aktą.

### 76d183b0f710
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
6 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo (toliau – Mokslo ir studijų įstatymas) ir kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų aukštosioms mokykloms suderinus tarpusavyje.
2. Finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Švietimo ir mokslo ministerijos, kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp:
1) kolegijų, kai asmuo pereina iš vienos kolegijos į kitą;
2) nevalstybinių aukštųjų mokyklų, kai asmuo pereina iš vienos nevalstybinės aukštosios mokyklos į kitą.

### 29d1a1e98126
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 6371661fdc0c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo (toliau – Mokslo ir studijų įstatymas) ir studijų programos keitimo tvarką reglamentuojančių kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų.
2. Finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Lietuvos Respublikos švietimo ir mokslo ministerijos (toliau – Švietimo ir mokslo ministerija), kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp kolegijų, kai asmuo pereina iš vienos kolegijos į kitą.

### 8a7a9a336171
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 8cbc4541e728
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas
Citing article, whole:
47 straipsnis. Investicinių vienetų ar akcijų pardavimas
1. Investuotojas investicinius vienetus ar akcijas įsigyja paprasta rašytine forma sudarydamas sutartį su valdymo įmone ar investicinių vienetų ar akcijų platintoju.
2. Investiciniai vienetai ar akcijos gali būti išleisti tik gavus pinigus į kolektyvinio investavimo subjekto sąskaitą, išskyrus šio straipsnio 4 dalyje ir šio įstatymo 57 straipsnio 2 dalyje nustatytą išimtį. Nuosavybės teisė į investicinius vienetus ar akcijas įgyjama nuo įrašo padarymo asmeninėje investicinių vienetų ar akcijų sąskaitoje. Įrašas asmeninėje investicinių vienetų ar akcijų sąskaitoje turi būti padarytas ne vėliau kaip per vieną darbo dieną nuo pinigų gavimo kolektyvinio investavimo subjekto sąskaitoje. Tuo atveju, kai investiciniai vienetai ar akcijos yra išleidžiami ne kiekvieną dieną, įrašas asmeninėje investicinių vienetų ar akcijų sąskaitoje turi būti padaromas nedelsiant, kai išleidžiami investiciniai vienetai ar akcijos. Jeigu papildomų investicinių vienetų ar akcijų priskiriama skirstant pelną, tai nuosavybės teisė atsiranda po to, kai asmeninėje investicinių vienetų ar akcijų sąskaitoje padaromas įrašas.
3. Vadovaujantis šiuo įstatymu įsteigtų kolektyvinio investavimo subjektų investiciniai vienetai ar akcijos gali būti platinami reguliuojamos rinkos ar daugiašalės prekybos sistemos operatoriaus ir (ar) atsiskaitymų sistemos techninėmis organizacinėmis priemonėmis priežiūros institucijos nustatyta tvarka.
4. Investiciniai vienetai ar akcijos gali būti išleisti kitu negu šio straipsnio 2 dalyje nustatytu laiku, jeigu tenkinamos visos šios sąlygos:
1) tokia galimybė nustatyta kolektyvinio investavimo subjekto steigimo dokumentuose;
2) investicinius vienetus ar akcijas įsigyja profesionalieji investuotojai arba tarpininkai, kurie platina šiuos investicinius vienetus ar akcijas ir juos įgyja neprofesionaliųjų investuotojų sąskaita ir jų naudai;
3) tokie investiciniai vienetai ar akcijos priskiriami atskirai klasei;
>>> 4) valdymo įmonei pateikiamos tinkamą prievolės šio straipsnio [[5 dalyje]] nustatytu terminu apmokėti įsigyjamus investicinius vienetus ar akcijas įvykdymą užtikrinančios priemonės;
5) sutartyje dėl investicinių vienetų ar akcijų įsigijimo nustatyta, kad investicinių vienetų ar akcijų įgijėjas įstatymų ir steigimo dokumentų nustatytas turtines ir neturtines teises, išskyrus nuosavybės teisę, įgyja tik apmokėjęs investicinius vienetus ar akcijas;
6) valdymo įmonė taiko veiksmingas investicinių vienetų ar akcijų apmokėjimo rizikos valdymo priemones ir procedūras.
5. Šio straipsnio 4 dalyje nustatytu atveju investiciniai vienetai ar akcijos turi būti apmokėti per 3 darbo dienas nuo investicinių vienetų ar akcijų išleidimo dienos.

### 8fd2df81410a
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 47 str. 4 d. 4 p. siunčia į 47 str. 5 d., o 47 str. 5 d. ( kolektyvinio investavimo subjektų įstatymas) siunčia atgal į 47 str. 4 d.
Reference: „5 dalyje“ at 47 str. 4 d. 4 p.
The other provision (47 str. 5 d.): Šio straipsnio 4 dalyje nustatytu atveju investiciniai vienetai ar akcijos turi būti apmokėti per 3 darbo dienas nuo investicinių vienetų ar akcijų išleidimo dienos.
Adopted / register number of the citing law: Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ŪKIO ĮMONIŲ TURTO PRIVATIZAVIMO Į S T A T Y M A S
Citing article, whole:
6 straipsnis. Privatizuojamo įmonės turto įsigijimo
tvarka
1. Privatizuojamas įmonės turtas įsigyjimas pirmiausia
gamybiniais-technologiniais komplektais, sudarytais
atsižvelgiant į asmenų pageidavimus ir įmonės kompleksinio žemės
reformos žemėtvarkos projekto sudarymo kriterijus.
Įsigyti atskiri komplektai, jų savininkų (pajininkų)
pageidavimu, gali būti jungiami arba skaidomi. Nutarimas dėl
komplektų jungimo arba skaidymo priimamas savininkų susirinkime,
kai už jį balsuoja daugiau kaip 2/3 gamybinio-technologinio
komplekto savininkų.
2. Ne mažiau kaip 5 procentai nupirkto turto (akcijų) vertės
turi būti apmokėta pinigais, kurie skiriami į Agrarinės reformos
fondą, sudaromą įmonių ilgalaikėms paskoloms, paimtoms iki 1990
m. sausio 1 d., grąžinti, agrarinės reformos tarnybų veiklos ir
kitoms su reforma susijusioms išlaidoms apmokėti Lietuvos
Respublikos Vyriausybės nustatyta tvarka.
3. Privatizavus žemės ūkio įmonės turtą ir nutraukus jos
veiklą 12 straipsnyje nurodyta tvarka, nerealizuotos žemės ūkio
įmonės išmokos netenka vertės.

### x9b46108ab83
Tool says: a time limit has passed.
Details: terminas 1990-01-01 ankstesnis už priėmimo datą 1991-07-30 | limit: 1990-01-01, adopted: 1991-07-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ŪKIO ĮMONIŲ TURTO PRIVATIZAVIMO Į S T A T Y M A S

---

## Lietuvos Respublikos saugaus eismo automobilių keliais įstatymas
Citing article, long: the part in question whole, the rest shortened:
25 straipsnis. Bendrieji reikalavimai transporto priemonėms ir priekaboms
1. Lietuvos Respublikoje viešajame eisme leidžiama dalyvauti tik techniškai tvarkingoms motorinėms transporto priemonėms ir (ar) priekaboms, išskyrus KET numatytus atveju […]
2. Dalyvauti viešajame eisme Lietuvos Respublikoje leidžiama nustatyta tvarka įregistruotoms motorinėms transporto priemonėms ir (ar) priekaboms, kurių privalomoji techni […]
3. Viešajame eisme dalyvaujančių motorinių transporto priemonių ir (ar) priekabų reikiamą techninę būklę, registravimą ir transporto priemonių valdytojų civilinės atsakom […]
4. Draudžiama dalyvauti viešajame eisme motorinėms transporto priemonėms, kurios pritaikytos eismui kairiąja kelio puse ir (ar) turi vairą dešinėje pusėje, taip pat priek […]
>>> 1) buvo įregistruotos Lietuvos Respublikoje iki 1993 m. gegužės 1 d.;
2) pripažintos istorinėmis motorinėmis transporto priemonėmis;
3) pagal konstrukciją ir įrangą yra skirtos specialioms darbo funkcijoms atlikti;
4) turi pagal susisiekimo ministro ar jo įgaliotos institucijos nustatytus reikalavimus numatytoje vietoje įrengtą netiesioginio matymo įrangą, skirtą vairuotojo priekini […]
5. Dalyvauti viešajame eisme leidžiama laikinai (iki 90 dienų per vienus metus) Lietuvos Respublikoje esančioms užsienio valstybėje įregistruotoms motorinėms transporto p […]
6. Motorinėms transporto priemonėms ir (ar) priekaboms, sugadintoms eismo ar kitokio įvykio metu, kai motorinės transporto priemonės neatitinka techninių reikalavimų (def […]
7. Susisiekimo ministerijos ar jos įgaliotos institucijos nustatyta tvarka panaikinti motorinių transporto priemonių ir (ar) priekabų privalomosios techninės apžiūros dok […]
1) policijos pareigūnai – visų motorinių transporto priemonių ir (ar) priekabų;
2) Lietuvos transporto saugos administracijos pareigūnai – motorinių transporto priemonių ir (ar) priekabų, kurių didžiausioji leidžiamoji masė didesnė kaip 3 500 kg, arb […]
3) muitinės įstaigų pareigūnai – motorinių transporto priemonių ir (ar) priekabų, kurios pritaikytos neteisėtam prekių (daiktų) gabenimui;
4) aplinkos apsaugos valstybinės kontrolės pareigūnai – M1, M2, M3, N1, N2, N3 klasių transporto priemonių, kurių į aplinką išmetami teršalai neatitinka techninių motorin […]
8. Draudžiama transporto priemonėje įrengti greitį matuoti trukdančias priemones ir daiktus, dalyvauti viešajame eisme transporto priemonėms, kurios nepriskirtos speciali […]
9. Pradedantiesiems vairuotojams draudžiama vairuoti motorines transporto priemones, kurios pritaikytos eismui kairiąja kelio puse ir (ar) turi vairą dešinėje pusėje.
10. Jeigu savivaldžio automobilio gamintojas numatė galimybę asmeniui tiesiogiai ar nuotoliniu būdu valdyti savivaldį automobilį, savivaldžio automobilio įranga privalo b […]
11. Savivaldis automobilis privalo būti toks, kad galėtų tinkamai ir saugiai važiuoti nekeldamas pavojaus kitiems eismo dalyviams, kitų asmenų ar jų turto saugumui ir apl […]
12. Elektrinės mikrojudumo priemonės, motorinio dviračio arba savo konstrukcija į juos panašios transporto priemonės, kuri viršija šiame įstatyme nustatytas galios ir gre […]

### x3069778fc79
Tool says: a time limit has passed.
Details: terminas 1993-05-01 ankstesnis už priėmimo datą 2000-10-12 | limit: 1993-05-01, adopted: 2000-10-12
Adopted / register number of the citing law: Lietuvos Respublikos saugaus eismo automobilių keliais įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas
Citing article, whole:
5 straipsnis. Karių išleidimo į atsargą amžiaus sąlygų taikymo
išimtis
>>> 1. Karininkams, kurie iki 1993 m. rugpjūčio 31 d. pradėjo tarnauti ir nepertraukiamai tarnauja krašto apsaugos sistemoje, iki to laiko turėjusiems jaunesniojo karininko laipsnį, netaikoma Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 45 straipsnio 4 dalyje nustatyta jaunesniųjų karininkų ir majorų (komandorų leitenantų) išleidimo į atsargą amžiaus sąlyga.
2. Šio straipsnio 1 dalyje nustatytas sąlygas atitinkantys jaunesnieji karininkai ir majorai (komandorai leitenantai) pagal Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 38 straipsnio 1 dalies 7 punktą išleidžiami į atsargą sukakę 47 metus.

### xdacd3002bf3
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 1998-05-05 | limit: 1993-08-31, adopted: 1998-05-05
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas

### xe1dece63d36
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 1998-05-05 | limit: 1993-08-31, adopted: 1998-05-05
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO ĮGYVENDINIMO Į S T A T Y M A S

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymas
Citing article, whole:
>>> iki 1990 m. kovo 11 d. visa Lietuvos valstybės teritorija buvo okupuota, ir primesti okupaciniai režimai buvo neteisėti;

### x648ae6187cb
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1997-01-23 | limit: 1990-03-11, adopted: 1997-01-23
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymas

### x8f6b80bea53
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1997-01-23 | limit: 1940-06-15, adopted: 1997-01-23
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
140^1 straipsnis. Seimo nario parašo atšaukimas
>>> 1. Seimo narys gali raštu atšaukti savo parašą dėl įstatymo projekto. Apie sprendimą atšaukti parašą Seimo narys raštu praneša Seimo posėdžių sekretoriatui.
2. Jeigu Seimo nario parašas atšaukiamas likus mažiau negu 24 valandoms iki Seimo posėdžių darbotvarkėje numatyto įstatymo projekto pateikimo Seimo posėdyje pagal šio statuto 73, 92 straipsnius ar 135 straipsnio 7 dalį laiko, jis neskaičiuojamas, tačiau laikoma, kad įstatymo projekto ar su jo svarstymu susijusios iniciatyvos teisė yra įgyvendinta.
DVIDEŠIMTASIS SKIRSNIS
ĮSTATYMŲ IR KITŲ SEIMO AKTŲ PROJEKTŲ PATEIKIMAS SEIMO POSĖDYJE

### 276c317dce74
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

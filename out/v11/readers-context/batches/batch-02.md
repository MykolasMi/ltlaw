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

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, long: the part in question whole, the rest shortened:
44 straipsnis. Leidimo laikinai gyventi išdavimas užsieniečiui, kuris ketina dirbti
1. Leidimas laikinai gyventi gali būti išduodamas užsieniečiui, kuris ketina dirbti Lietuvos Respublikoje, kai:
1) užsienietis yra Europos Sąjungos ar Europos laisvosios prekybos asociacijos valstybėje narėje įsteigtos įmonės darbuotojas, dirbantis pagal neterminuotą darbo sutartį, […]
2) užsienietis atitinka šias sąlygas ir dėl jo pateikiami darbdavio įsipareigojimai:
a) užsienietis ketina dirbti ne trumpesnį negu 6 mėnesių laikotarpį visą darbo laiko normą ir pateikiamas tai patvirtinantis darbdavio įsipareigojimas įdarbinti užsieniet […]
b) užsienietis turi arba kvalifikaciją, susijusią su atliktinu darbu, arba ne mažesnę negu 1 metų darbo patirtį per pastaruosius 3 metus, susijusią su atliktinu darbu, ir […]
3) užsienietis ketina dirbti pagal laikinojo darbo sutartį ir turi arba kvalifikaciją, susijusią su atliktinu darbu, arba ne mažesnę negu 1 metų darbo patirtį per pastaru […]
2. Užsieniečių, kuriems leidimai laikinai gyventi išduodami pagal šio straipsnio 1 dalies 2 ir 3 punktą, skaičius nustatomas šio Įstatymo 57^1 straipsnyje nustatyta tvark […]
3. Šio straipsnio 1 dalies 2 punkto b papunktyje nurodytų sąlygų neturi atitikti užsienietis, kuris, Lietuvos Respublikoje pabaigęs studijas ar mokymąsi pagal formaliojo  […]
4. Kvota netaikoma užsieniečiui, kuris kreipiasi dėl leidimo laikinai gyventi išdavimo šiame straipsnyje nustatytu pagrindu ir kuris pabaigė studijas ar mokymąsi pagal be […]
5. Išnaudojus kvotą pagal šio Įstatymo 57^1 straipsnio 3 dalį, leidimas laikinai gyventi šio straipsnio 1 dalies 2 ar 3 punkte nurodytu pagrindu gali būti išduotas tik už […]
6. Leidimas laikinai gyventi išduodamas arba keičiamas užsieniečio darbo Lietuvos Respublikoje laikotarpiui, bet ne ilgiau kaip 2 metams. Kai užsienietis kreipiasi dėl le […]
7. Leidimas laikinai gyventi gali būti keičiamas, jeigu užsienietis ketina toliau dirbti Lietuvos Respublikoje ir atitinka šio straipsnio 1 dalies 1, 2 ar 3 punkte nustat […]
8. Jeigu užsienietis trumpiau negu 2 metus turi leidimą laikinai gyventi, išduotą šio straipsnio 1 dalies 2 ar 3 punkte nurodytu pagrindu, leidimo laikinai gyventi galiojimo laikotarpiu pasibaigus darbo santykiams, pateikęs šio Įstatymo 36 straipsnio 1 dalies 3 punkte nurodytą pranešimą, ne vėliau kaip per 3 mėnesius nuo darbo santykių pabaigos gali kreiptis į Migracijos departamentą dėl darbdavio pakeitimo šio straipsnio 10 dalyje nustatyta tvarka. Jeigu užsienietis ilgiau negu 2 metus turi leidimą laikinai gyventi, išduotą šio straipsnio 1 dalies 2 ar 3 punkte nurodytu pagrindu, leidimo laikinai gyventi galiojimo laikotarpiu pasibaigus darbo santykiams, pateikęs šio Įstatymo 36 straipsnio 1 dalies 3 punkte nurodytą pranešimą, ne vėliau kaip per 6 mėnesius nuo darbo santykių pabaigos gali kreiptis į Migracijos departamentą dėl darbdavio pakeitimo šio straipsnio 10 dalyje nustatyta tvarka.
9. Kai pasibaigia užsieniečio darbo santykiai, jis privalo išvykti iš Lietuvos Respublikos, išskyrus:
1) šio Įstatymo 11 straipsnio 2–5 dalyse nurodytus atvejus;
>>> 2) šio straipsnio [[8 dalyje]] nurodytu atveju, kai jis pateikia šio Įstatymo 36 straipsnio 1 dalies 3 punkte nurodytą pranešimą per 10 darbo dienų nuo darbo santykių nutraukimo;
3) šio Įstatymo 50 straipsnio 2^1 dalyje nurodytus atvejus;
4) atvejus, kai jam išduodamas leidimas gyventi kitu šio Įstatymo nustatytu pagrindu.
10. Užsienietis, kuriam leidimas laikinai gyventi išduotas pagal šio straipsnio 1 dalies 2 ar 3 punktą, gali pakeisti darbdavį arba darbo funkciją pas tą patį darbdavį. P […]
11. Jeigu su užsieniečiu ketinama sudaryti darbo keliems darbdaviams sutartį, šio straipsnio 1 dalies 2 punkto a papunktyje numatytą įsipareigojimą pateikia pirmasis darb […]
12. Darbdavys, teikiantis įsipareigojimą įdarbinti užsienietį, arba visi užsieniečio darbdaviai tuo atveju, kai su užsieniečiu ketinama sudaryti darbo keliems darbdaviams […]
1) turi licencijuojamą veiklą reglamentuojančių Lietuvos Respublikos teisės aktų nustatytas licencijas ir (ar) leidimus tokiai veiklai vykdyti bei atitinka licencijuojamo […]
2) jam nebuvo skirta administracinė nuobauda pagal Administracinių nusižengimų kodeksą už nepranešimą apie pasikeitusius užsieniečio duomenis ar melagingų duomenų pateiki […]
3) nenustatoma šio Įstatymo 35 straipsnio 1 dalies 16 ar 19 punkte nurodytų atsisakymo išduoti ar pakeisti leidimą laikinai gyventi pagrindų;
4) vykdo veiklą, kuriai kviečia užsienietį, ne trumpiau negu pastaruosius 6 mėnesius;
5) nėra rimto pagrindo manyti, kad jo įmonė yra fiktyvi arba kad gali kilti jo kviečiamų užsieniečių nelegalios migracijos grėsmė.
13. Jeigu darbdavys arba nors vienas iš visų darbdavių, ketinančių įdarbinti užsienietį pagal darbo keliems darbdaviams sutartį, neatitinka bent vienos iš šio straipsnio  […]
14. Šio straipsnio 12 dalies nuostatos netaikomos darbdaviui, su kuriuo sudaryta investicijų sutartis Investicijų įstatymo 13^1 straipsnyje nustatyta tvarka ar stambaus p […]

Cited place: in the same article, shown above.

OLDER EDITION (2026-05-01) of the cited article:
44 straipsnis. Leidimo laikinai gyventi išdavimas užsieniečiui, kuris ketina dirbti
1. Leidimas laikinai gyventi gali būti išduodamas užsieniečiui, kuris ketina dirbti Lietuvos Respublikoje, kai jis:
1) yra Europos Sąjungos ar Europos laisvosios prekybos asociacijos valstybėje narėje įsteigtos įmonės darbuotojas, dirbantis pagal neterminuotą darbo sutartį, šios įmonės […]
2) atitinka šias sąlygas:
a) pateikiamas darbdavio įsipareigojimas įdarbinti užsienietį pagal darbo sutartį ne trumpesniam negu 6 mėnesių laikotarpiui ir nustatyti visą darbo laiko normą. Jeigu už […]
Papunkčio pakeitimai:
b) pateikiama darbdavio informacija arba apie užsieniečio turimą kvalifikaciją, susijusią su atliktinu darbu, ir jo turimą ne mažesnę negu vienų metų darbo patirtį per pa […]
c) Neteko galios nuo 2025-01-01
Papunkčio naikinimas:
1^1. Užsieniečių, kuriems leidimai laikinai gyventi išduodami pagal šio straipsnio 1 dalies 2 punktą, skaičius nustatomas šio Įstatymo 57^1 straipsnyje nustatyta tvarka ( […]
2. Šio straipsnio 1 dalies 2 punkto b papunktyje nurodytos sąlygos netaikomos užsieniečiui, kuris, Lietuvos Respublikoje pabaigęs studijas ar mokymąsi pagal formaliojo pr […]
2^1. Šio straipsnio 1 dalies 2 punkto c papunktis netaikomas užsieniečiui, kuris pabaigė studijas ar mokymąsi pagal formaliojo profesinio mokymo programą Lietuvos Respubl […]
2^2. Išnaudojus kvotą pagal šio Įstatymo 57^1 straipsnio 3 dalį, leidimas laikinai gyventi šio straipsnio 1 dalies 2 punkto pagrindu gali būti išduotas tik užsieniečiui,  […]
3. Leidimas laikinai gyventi išduodamas arba keičiamas užsieniečio darbo Lietuvos Respublikoje laikotarpiui, bet ne ilgiau kaip 2 metams.
4. Leidimas laikinai gyventi gali būti keičiamas, jeigu užsienietis ketina toliau dirbti Lietuvos Respublikoje ir atitinka šio straipsnio 1 dalies 1 ar 2 punkte nustatyta […]
5. Kai pasibaigia užsieniečio darbo santykiai, jis privalo išvykti iš Lietuvos Respublikos, išskyrus šio Įstatymo 11 straipsnio 2–5 dalyse ir 50 straipsnio 2^1 dalyje nur […]
6. Jeigu užsienietis, kuriam leidimas laikinai gyventi išduotas pagal šio straipsnio 1 dalies 2 punktą, pageidauja pakeisti darbdavį arba darbo funkciją pas tą patį darbd […]
7. Jeigu su užsieniečiu ketinama sudaryti darbo keliems darbdaviams sutartį, šio straipsnio 1 dalies 2 punkto a papunktyje numatytą įsipareigojimą pateikia pirmasis darbd […]
8. Darbdavys, teikiantis įsipareigojimą įdarbinti užsienietį, arba visi užsieniečio darbdaviai tuo atveju, kai su užsieniečiu ketinama sudaryti darbo keliems darbdaviams sutartį, turi atitikti šias sąlygas:
1) turi licencijuojamą veiklą reglamentuojančių Lietuvos Respublikos teisės aktų nustatytas licencijas ir (ar) leidimus tokiai veiklai vykdyti bei atitinka licencijuojamos veiklos vykdymo sąlygas, jeigu užsienietį ketinama įdarbinti licencijuojamai veiklai;
2) jam nebuvo skirta administracinė nuobauda pagal Administracinių nusižengimų kodeksą už nepranešimą apie pasikeitusius užsieniečio duomenis ar melagingų duomenų pateikimą kviečiant užsienietį atvykti į Lietuvos Respubliką arba pagalbą kitu neteisėtu būdu užsieniečiui gauti teisę būti ar gyventi Lietuvos Respublikoje patvirtinantį dokumentą arba nuo dienos, kurią skirta bauda sumokėta ar įpareigojimas įvykdytas, praėjo daugiau kaip vieni metai;
3) nenustatoma šio Įstatymo 35 straipsnio 1 dalies 16 ar 19 punkte nurodytų atsisakymo išduoti ar pakeisti leidimą laikinai gyventi pagrindų;
4) vykdo veiklą, kuriai kviečia užsienietį, ne trumpiau negu pastaruosius 6 mėnesius;
5) nėra rimto pagrindo manyti, kad jo įmonė yra fiktyvi arba kad gali kilti jo kviečiamų užsieniečių nelegalios migracijos grėsmė.
9. Jeigu darbdavys arba nors vienas iš visų darbdavių, ketinančių įdarbinti užsienietį pagal darbo keliems darbdaviams sutartį, neatitinka bent vienos iš šio straipsnio 8 […]
10. Šio straipsnio 8 dalies nuostatos netaikomos darbdaviui, su kuriuo sudaryta investicijų sutartis Investicijų įstatymo 13^1 straipsnyje nustatyta tvarka ar stambaus pr […]

### 58b8ba2a442f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „8 dalyje“ veda į  įstatymas dėl užsieniečių teisinės padėties 44 str. 8 d., bet tekstas, kuris ten buvo 2026-05-01 redakcijoje, dabar yra 44 str. 12 d.
Reference: „8 dalyje“ at 44 str. 9 d. 2 p.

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

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
31^1 straipsnis. Valstybinės ligonių kasos direktoriaus sprendimai, priimami vykdant asmens sveikatos priežiūros įstaigų, vaistinių ir kitų ūkio subjektų, sudariusių sutartis su Valstybine ligonių kasa, veiklos priežiūrą
1. Valstybinės ligonių kasos direktorius, vykdydamas asmens sveikatos priežiūros įstaigų, vaistinių ir kitų ūkio subjektų, sudariusių šio Įstatymo 26, 26^1 ir 26^2 straipsniuose nurodytas sutartis su Valstybine ligonių kasa, veiklos priežiūrą, priima šiuos sprendimus dėl poveikio priemonių taikymo:
1) sustabdyti sutarties vykdymą arba nutraukti sutartį su asmens sveikatos priežiūros įstaiga dėl tų asmens sveikatos priežiūros paslaugų, dėl kurių sustabdytas ar panaikintas licencijos asmens sveikatos priežiūros veiklai galiojimas, sustabdyti sutarties vykdymą arba nutraukti sutartį su vaistine, jeigu sustabdomas ar panaikinamas vaistinės veiklos licencijos galiojimas (sutarties vykdymas stabdomas iki atitinkamos licencijos galiojimo sustabdymo panaikinimo dienos);
2) pateikti rašytinį nurodymą asmens sveikatos priežiūros įstaigai, vaistinei ar kitam ūkio subjektui pašalinti įstatymų ir (arba) kitų teisės aktų pažeidimus;
3) įpareigoti grąžinti asmens sveikatos priežiūros įstaigos, vaistinės ar kito ūkio subjekto neteisėtai gautas Privalomojo sveikatos draudimo fondo biudžeto lėšas;
4) pateikti rašytinį nurodymą asmens sveikatos priežiūros įstaigai, vaistinei ar kitam ūkio subjektui grąžinti apdraustajam neteisėtai paimtą iš jo mokestį už asmens sveikatos priežiūros paslaugas, vaistus, medicinos pagalbos priemones ir medicinos priemones, jeigu asmens sveikatos priežiūros paslaugas ir (arba) vaistus, medicinos pagalbos priemones ir (arba) medicinos priemones jis turėjo gauti nemokamai;
5) 30 kalendorinių dienų sustabdyti sutarties arba jos dalies vykdymą dėl tų asmens sveikatos priežiūros paslaugų, vaistų, medicinos pagalbos priemonių ar medicinos priemonių nuomos, dėl kurių priimtas šios dalies 2–4 punktuose nurodytas sprendimas nebuvo įvykdytas per 30 kalendorinių dienų nuo jo priėmimo dienos, o neįvykdžius šio sprendimo iki sutarties arba jos dalies galiojimo sustabdymo termino pabaigos, nutraukti sutartį arba jos dalį.
>>> 2. Nustačius įstatymų ir (arba) kitų teisės aktų reikalavimų pažeidimo faktą, kuris vertintinas kaip mažareikšmis teisės aktų reikalavimų pažeidimas, Valstybinės ligonių kasos direktoriaus šio straipsnio 1 dalies 5 punkte nurodytas sprendimas nutraukti sutartį arba jos dalį neįvykdžius šios dalies [[2–4 punktuose]] nurodyto sprendimo iki sutarties arba jos dalies galiojimo sustabdymo termino pabaigos negali būti priimamas. Jei mažareikšmį teisės aktų reikalavimų pažeidimą galima ištaisyti nedelsiant, dalyvaujant asmens sveikatos priežiūros įstaigos, vaistinės ar kito ūkio subjekto veiklos priežiūrą atliekančiam Valstybinės ligonių kasos valstybės tarnautojui, tokio pažeidimo tyrimas nutraukiamas, įstatymų numatytos kitos poveikio priemonės neskiriamos, o ūkio subjektui pareiškiama žodinė pastaba. Tais atvejais, kai mažareikšmio teisės aktų reikalavimų pažeidimo nedelsiant, dalyvaujant ūkio subjektų veiklos priežiūrą atliekančiam Valstybinės ligonių kasos valstybės tarnautojui, ištaisyti negalima, ūkio subjektui pateikiamas rašytinis nurodymas pašalinti mažareikšmį teisės aktų reikalavimų pažeidimą ir nustatomas protingas pažeidimo pašalinimo terminas, kuris gali būti pratęstas vieną kartą. Įstatymų ir (arba) kitų teisės aktų reikalavimų pažeidimų, kurie laikomi mažareikšmiais, kriterijų aprašą, taip pat šių pažeidimų pašalinimo terminus tvirtina sveikatos apsaugos ministras ar jo įgaliota institucija.
3. Valstybinės ligonių kasos direktoriaus šio straipsnio 1 dalies 2–5 punktuose nurodyti sprendimai turi būti priimti ne vėliau kaip per 3 mėnesius nuo asmens sveikatos priežiūros įstaigų, vaistinių ir kitų ūkio subjektų, sudariusių šio Įstatymo 26, 26^1 ir 26^2 nurodytas sutartis su Valstybine ligonių kasa, veiklos patikrinimo atlikimo dienos. Valstybinės ligonių kasos direktoriaus šio straipsnio 1 dalies 1 punkte nurodytas sprendimas priimamas ne vėliau kaip per 5 darbo dienas nuo informacijos apie licencijos galiojimo sustabdymą ar panaikinimą gavimo dienos.
4. Valstybinės ligonių kasos direktorius, prieš priimdamas šio straipsnio 1 dalies 2–5 punktuose nurodytus sprendimus, nustato tikrintai asmens sveikatos priežiūros įstaigai, vaistinei ar kitam ūkio subjektui 14 dienų terminą paaiškinimams pateikti.
5. Asmens sveikatos priežiūros įstaigos, vaistinės ar kito ūkio subjekto įgaliotų asmenų paaiškinimų nepateikimas ar neatvykimas į svarstymą, apie kurį asmens sveikatos priežiūros įstaiga, vaistinė ar kitas ūkio subjektas buvo tinkamai informuoti, netrukdo priimti šio straipsnio 1 dalyje nurodytų sprendimų.
6. Valstybinės ligonių kasos direktoriaus priimti šio straipsnio 1 dalyje nurodyti sprendimai ne vėliau kaip per 3 darbo dienas nuo jų priėmimo dienos pateikiami asmens sveikatos priežiūros įstaigai, vaistinei ar kitam ūkio subjektui.
7. Valstybinės ligonių kasos direktoriaus šio straipsnio 1 dalyje nurodyti sprendimai gali būti skundžiami Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka. Apskundimas nesustabdo šių sprendimų vykdymo.

Cited place: in the same article, shown above.

### 10f9ca34a462
Tool says: the cited place does not exist in the same law.
Details: „2–4 punktuose“ → Lietuvos Respublikos sveikatos draudimo įstatymas 31^1 str. 2 d. 2 p.
Reference: „2–4 punktuose“ at 31^1 str. 2 d.

### d2c8a1ed9da4
Tool says: the cited place does not exist in the same law.
Details: „2–4 punktuose“ → Lietuvos Respublikos sveikatos draudimo įstatymas 31^1 str. 2 d. 4 p.
Reference: „2–4 punktuose“ at 31^1 str. 2 d.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
3^8 straipsnis. Seimo nario įgaliojimai nutrūksta, kai:
1) pasibaigia įgaliojimų laikas arba susirenka į pirmąjį posėdį pirmalaikiuose rinkimuose išrinktas Seimas;
2) jis miršta;
3) atsistatydina raštišku pareiškimu;
4) teismas pripažįsta jį neveiksniu;
5) Seimas panaikina jo mandatą apkaltos proceso tvarka;
>>> 6) rinkimai pripažįstami negaliojančiais arba šiurkščiai pažeidžiamas Seimo rinkimų įstatymas;
7) pereina dirbti arba per 3 mėnesius neatsisako darbo, nesuderinamo su Seimo nario pareigomis;
8) netenka Lietuvos Respublikos pilietybės.
¶1 1a skirsnis. Seimo nario veikla

### bfcdb25345aa
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Seimo rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.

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
3. Likvidatorius Įmonių rejestro įstatymo nustatyta tvarka praneša bendrovę registravusiam rejestro tvarkytojui apie bendrovės statuso pasikeitimą ir duomenis apie likvidatorių. Bendrovei įgijus likviduojamos įmonės statusą, prieš jos pavadinimą rašomas žodis „likviduojama“.
4. Likviduojama bendrovė gali sudaryti tik tuos sandorius, kurie susiję su jos likvidavimu, taip pat kitus, kurie numatyti likvidavimo nutarime.
5. Apie bendrovės likvidavimą viešai skelbiama tris kartus su ne mažesniais kaip 2 mėnesių intervalais arba kiekvienam akcininkui ir kreditoriui pranešama raštu.
6. Bendrovės turtas gali būti dalijamas akcininkams tik praėjus 2 mėnesiams nuo tos dienos, kai trečią kartą buvo viešai paskelbta apie bendrovės likvidavimą arba pranešta visiems akcininkams ir kreditoriams.
>>> 7. Jeigu kyla ginčų dėl bendrovės skolų mokėjimo, bendrovės turtas negali būti dalijamas akcininkams, kol teismas neišspręs šio ginčo ir nebus atsiskaityta su kreditoriais. Ginčai dėl bendrovės užstatyto turto nagrinėjami Lietuvos Respublikos hipotekos įstatymo nustatyta tvarka.
8. Sumokėjus mokesčius į biudžetą, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki likviduojamos įmonės išregistravimo įstatymų nustatyta tvarka, atsiskaičius su kreditoriais ir darbuotojais, likęs likviduotos bendrovės turtas akcininkams padalijamas proporcingai jiems nuosavybės teise priklausančių akcijų nominaliai vertei. Analogiškai dalijamas ir vėliau išaiškėjęs bendrovės turtas. Jei bendrovės akcijos suteikia skirtingas teises, tai turto dalybose į tas teises turi būti atsižvelgta.
9. Priėmus sprendimą likviduoti bendrovę ir jos likvidatoriui atsiskaičius bent su vienu akcininku (paskyrus ir perdavus akcininkui likusio bendrovės turto dalį), likviduojamos bendrovės visuotinis akcininkų susirinkimas netenka teisės keisti likviduojamos įmonės statuso.

### 1c2a01c98c87
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos hipotekos įstatymas
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2014 metų rodiklių patvirtinimo ĮSTATYMAS
Citing article, whole:
4 straipsnis. Lėšos Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms užimtumo rėmimo priemonėms įgyvendinti, užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti ir darbo rinkos paslaugoms teikti
>>> 1. Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms užimtumo rėmimo priemonėms įgyvendinti 2014 metais skirti 100 000 tūkst. litų nedarbo draudimo lėšų.
2. Užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti ir darbo rinkos paslaugoms teikti 2014 metais skirti 71 488 tūkst. litų.

### 676714d7fe45
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos užimtumo rėmimo įstatymas
Register: the cited law is not in force since 2017-07-01.

---

## Lietuvos Respublikos geležinkelių transporto kodekso patvirtinimo, įsigaliojimo ir taikymo įstatymas. Geležinkelių transporto kodeksas
Citing article, whole:
25^1 straipsnis. Vežimo geležinkelių transportu rinkos segmentų nustatymas
1. Viešosios geležinkelių infrastruktūros valdytojas, nustatydamas vežimo geležinkelių transportu rinkos segmentų, kuriuose gali būti taikomi antkainiai, sąrašą, vadovaujasi veiksmingumo, skaidrumo ir nediskriminavimo principais ir atsižvelgia į geležinkelio įmonių (vežėjų), pateikusių viešosios geležinkelių infrastruktūros valdytojo nurodytus duomenis, pasiektą produktyvumo padidėjimą.
2. Viešosios geležinkelių infrastruktūros valdytojas, vertindamas ir nustatydamas, ar atitinkamuose vežimų geležinkelių transportu rinkos segmentuose veiklą vykdančios geležinkelio įmonės (vežėjai) šiuos antkainius gali mokėti, be kitų duomenų, vertina jam pateiktus geležinkelio įmonių (vežėjų) duomenis. Šioje dalyje nurodytų geležinkelio įmonių (vežėjų) teiktinų duomenų apimtį ir tvarką nustato ir Tinklo nuostatuose nurodo viešosios geležinkelių infrastruktūros valdytojas.
3. Viešosios geležinkelių infrastruktūros valdytojas, prieš nustatydamas vežimo geležinkelių transporto rinkos segmentus, kuriuose gali būti taikomi antkainiai, turi įvertinti krovinių vežimo geležinkelių transportu paslaugų, viešųjų paslaugų ir kitų keleivių vežimo geležinkelių transportu paslaugų segmentus ir papildomai įvertinti bent jau šias vežimo geležinkelių transportu rinkos segmentų poras:
1) keleivių, bagažo ir krovinių vežimo geležinkelių transportu paslaugos;
2) pavojingųjų krovinių ir kitų krovinių vežimo geležinkelių transportu paslaugos;
3) vežimo vietiniais ir tarptautiniais maršrutais paslaugos;
4) keleivių vežimo kombinuotuoju transportu ir keleivių vežimo tiesioginiais traukiniais (keleiviniais traukiniais, kuriais į reikiamą stotį galima nuvažiuoti be persėdimų) paslaugos;
5) krovinių vežimo tiesioginiais traukiniais (traukiniais, kurie iš pradinės geležinkelio stoties į galinę stotį važiuoja neperformuoti tarpinėse geležinkelio stotyse) ir krovinių vežimo rinktiniais traukiniais (traukiniais, kurie pagal poreikį išvežioja į tarpines geležinkelio stotis ir iš jų surenka vagonus) paslaugos;
6) reguliariosios ir nereguliariosios vežimo geležinkelių transportu paslaugos.
4. Viešosios geležinkelių infrastruktūros valdytojas, atlikęs šio straipsnio 2 dalyje nurodytų vežimo geležinkelių transportu rinkos segmentų vertinimą, turi teisę vežimo geležinkelių transportu rinkos segmentus, kuriuose gali būti taikomi antkainiai, išskirti pagal vežamus krovinius ar keleivius.
5. Viešosios geležinkelių infrastruktūros valdytojas, atlikdamas vežimo geležinkelių transportu rinkos segmentų vertinimą, taip pat nustato ir apibrėžia tuos geležinkelių transporto rinkos segmentus, kuriuose geležinkelio įmonės (vežėjai) šiuo metu nevykdo veiklos, tačiau gali pradėti teikti keleivių, bagažo ir (ar) krovinių vežimo geležinkelių transportu paslaugas. Antkainiai vežimo geležinkelių transportu rinkos segmentuose, kuriuose geležinkelio įmonės (vežėjai) nevykdo veiklos, negali būti nustatyti.
6. Viešosios geležinkelių infrastruktūros valdytojas, atlikęs vežimo geležinkelių transportu rinkos segmentų vertinimą ir nustatęs vežimo geležinkelių transportu rinkos segmentus, kuriuose gali būti taikomi antkainiai, patvirtina Vežimo geležinkelių transportu rinkos segmentų, kuriuose gali būti taikomi antkainiai, sąrašą ir šį sąrašą nurodo Tinklo nuostatuose.
7. Viešosios geležinkelių infrastruktūros valdytojo nustatytų vežimo geležinkelių transportu rinkos segmentų, kuriuose gali būti taikomi antkainiai, sąraše turi būti nurodomos bent krovinių vežimo geležinkelių transportu paslaugos, viešosios paslaugos ir kitos keleivių vežimo geležinkelių transportu paslaugos, taip pat vežimo geležinkelių transportu rinkos segmentai, kuriuose geležinkelio įmonės (vežėjai) šiuo metu nevykdo veiklos.
8. Nustatytus vežimo geležinkelių transportu rinkos segmentus, kuriuose gali būti taikomi antkainiai, viešosios geležinkelių infrastruktūros valdytojas šiame straipsnyje nustatyta tvarka turi peržiūrėti ne rečiau kaip kartą per 5 metus.

### 4e7d5591966f
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 25^1

---

## Lietuvos Respublikos 2000 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
14 straipsnis. Melioracijos ir dirvų kalkinimo darbų finansavimas
>>> ¶1 Lietuvos Respublikos Vyriausybė, įgyvendindama Žemės ūkio ekonominių santykių valstybinio reguliavimo įstatymą, nustato, kad melioracijos ir dirvų kalkinimo darbai bus finansuojami iš valstybės biudžeto ir iš melioracijos ir vandentvarkos įrenginių naudotojų surinktų lėšų įstatymų nustatyta tvarka.

### 55d61b5315c8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos žemės ūkio ekonominių santykių valstybinio reguliavimo įstatymas
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
256 straipsnis. Reikalavimų dėl Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nustatytų teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, pažeidimas
1. Prašymo įregistruoti nustatytas Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytas teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygos, Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytos teritorijos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
>>> 2. Šio straipsnio [[1 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
3. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytų teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, ir neįregistravus jų Nekilnojamojo turto registre
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio eurų.
5. Ūkinės ir (ar) kitokios veiklos vykdymas nustatytose Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytose teritorijose pažeidžiant šiose teritorijose taikomas specialiąsias žemės naudojimo sąlygas
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
>>> 6. Šio straipsnio [[5 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų septyniasdešimt iki vieno tūkstančio eurų.
7. Ūkinės ir (ar) kitokios veiklos vykdymas paviršiniuose vandens telkiniuose pažeidžiant šiuose vandens telkiniuose taikomas specialiąsias žemės naudojimo sąlygas
užtraukia baudą asmenims nuo trijų šimtų iki penkių šimtų šešiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų iki vieno tūkstančio keturių šimtų penkiasdešimt eurų.
8. Šio straipsnio 7 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo penkių šimtų penkiasdešimt iki vieno tūkstančio dviejų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo vieno tūkstančio dviejų šimtų iki dviejų tūkstančių trijų šimtų eurų.

Cited place: in the same article, shown above.

OLDER EDITION (2020-01-01) of the cited article:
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

OLDER EDITION (2020-01-01) of the citing provision (256 str. 2 d.):
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.

OLDER EDITION (2020-01-01) of the citing provision (256 str. 6 d.):
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų septyniasdešimt iki vieno tūkstančio eurų.

### 997084d4647a
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 256 str. 1 d., bet tekstas, kuris ten buvo 2020-01-01 redakcijoje, dabar yra 256 str. 1 d.
Reference: „1 dalyje“ at 256 str. 2 d.

### 31bb8a944545
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 256 str. 5 d., bet tekstas, kuris ten buvo 2020-01-01 redakcijoje, dabar yra 256 str. 5 d.
Reference: „5 dalyje“ at 256 str. 6 d.

---

## Lietuvos Respublikos ūkinių bendrijų įstatymas
Citing article, whole:
21 straipsnis. Likviduojamosios bendrijos turto padalijimas
1. Atsiskaičius su kreditoriais pagal bendrijos prievoles, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki bendrijos veiklos nutraukimo įregistravimo įstatymų nustatyta tvarka, likusį turtą likvidatoriai padalija bendrijos nariams. Pirmiausia atsiskaitoma su komanditoriais. Komanditoriams, įnešusiems visą įnašą, grąžinama visa jo suma. Tikriesiems nariams ir neįnešusiems viso sutartyje numatyto įnašo komanditoriams likusį turtą likvidatoriai padalija proporcingai jų dalies dydžiui. Bendrijos nuostoliai paskirstomi tikriesiems jos nariams proporcingai jų dalies dydžiui, o komanditoriams – proporcingai jų nepadaryto įnašo sumai.
2. Jeigu likvidavimo metu išaiškėja ginčytinos prievolės, tai jų vykdymui iš bendro turto išskiriama atitinkama suma, kuri įnešama į notariato depozitinę sąskaitą.
3. Iškilus narių ginčui dėl likusio po kreditorių reikalavimų patenkinimo turto padalijimo, likvidatoriai sustabdo turto dalijimą. Likviduojamosios bendrijos narių tarpusavio ginčai, taip pat jų ginčai su likvidatoriais nagrinėjami teismine tvarka.
4. Patenkinus kreditorių turtinius reikalavimus, buvę nariai, kontroliuojant likvidatoriams, gali susitarti dėl kitokių likusio turto pasidalijimo sąlygų.
5. Bendrijos tikrieji nariai kartu su likvidatoriais surašo bendrijos likvidavimo aktą ir jį įregistruoja.
>>> 6. Likviduojant bankrutavusią bendriją, jos turtas dalijamas Lietuvos Respublikos įmonių bankroto įstatymo nustatyta tvarka.
7. Likviduotos bendrijos ilgo ir laikino saugojimo dokumentai perduodami saugoti vietos savivaldos institucijai. Buvę bendrijos nariai ir jų įpėdiniai turi teisę susipažinti su saugomais dokumentais ir gauti jų nuorašus.
LIETUVOS RESPUBLIKOS
AUKŠČIAUSIOSIOS TARYBOS PIRMININKAS V. LANDSBERGIS
Vilnius, 1990 m. spalio 16 d.
Nr. I-676
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos ūkinių bendrijų įstatymo pakeitimo
2.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos ūkinių bendrijų įstatymo pakeitimo
3.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos ūkinių bendrijų įstatymo papildymo
4.
Lietuvos Respublikos Seimas, Įstatymas
Dėl kai kurių Lietuvos Respublikos įstatymų, reglamentuojančių įmonių veiklą, pakeitimo ir papildymo
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos ūkinių bendrijų įstatymo 2 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos ūkinių bendrijų įstatymo 21 straipsnio papildymo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos ūkinių bendrijų įstatymo 21 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos ūkinių bendrijų įstatymo 12 straipsnio papildymo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos ūkinių bendrijų įstatymo 17 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos ūkinių bendrijų įstatymas

### 0115f74c7ce5
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos investicijų įstatymas
Citing article, whole:
15^1 straipsnis. Viešojo ir privataus sektorių partnerystės samprata, būdai ir taikymo principai
1. Viešojo ir privataus sektorių partnerystė suprantama kaip įstatymuose nustatytas viešojo sektoriaus subjekto (toliau – viešasis subjektas) ir privataus sektoriaus subjekto (toliau – privatus subjektas) ilgalaikis bendradarbiavimas, kai viešojo ir privataus sektorių partnerystės sutartimis:
1) viešasis subjektas suteikia privačiam subjektui teisę vykdyti viešojo subjekto funkcijoms priskirtą veiklą ir (ar) teisę vykdyti ekonominę veiklą (toliau kartu – vykdoma veikla), kai vykdomos veiklos rezultato naudotojai yra visuomenė ar jos grupės arba viešasis subjektas;
2) privatus subjektas privačias lėšas investuoja į vykdomą veiklą ir (ar) jai vykdyti reikalingą turtą, prisiimdamas su perduodamos veiklos vykdymu susijusią riziką, už šios veiklos vykdymą iš viešojo subjekto gaudamas atlygį ir (ar) gaudamas ekonominės veiklos pajamų.
2. Viešojo ir privataus sektorių partnerystės būdai:
1) koncesija, kaip tai apibrėžta Lietuvos Respublikos koncesijų įstatyme;
>>> 2) valdžios ir privataus subjektų partnerystė, kaip tai apibrėžta šio įstatymo [[15^3 straipsnyje]].
3. Viešasis subjektas yra:
>>> 1) įgyvendinant valdžios ir privataus subjektų partnerystę – valdžios subjektas, nurodytas šio įstatymo [[15^3 straipsnio 2 dalies 1 punkte]];
2) suteikiant koncesiją – atitinkamai Lietuvos Respublikos Vyriausybės arba savivaldybės tarybos įgaliota suteikiančioji institucija, kaip ji suprantama pagal Koncesijų įstatymą.
4. Privatus subjektas yra:
>>> 1) įgyvendinant valdžios ir privataus subjektų partnerystę – privatus subjektas, nurodytas šio įstatymo [[15^3 straipsnio 2 dalies 2 punkte]];
2) suteikiant koncesiją – koncesininkas, kaip jis apibrėžtas Koncesijų įstatyme, arba koncesijos sutartiniams įsipareigojimams vykdyti koncesininko įsteigtas juridinis asmuo, jeigu reikalavimas įsteigti tokį asmenį nustatytas koncesininko atrankos dokumentuose.
5. Viešojo ir privataus sektorių partnerystei taikomi viešųjų finansų valdymą ir kontrolę reglamentuojantys teisės aktai.
6. Viešojo ir privataus sektorių partnerystė planuojama strateginio valdymo sistemą reglamentuojančiuose teisės aktuose nustatyta tvarka. Jei šių teisės aktų nustatyta tvarka rengiamas investicijų projektas, kurį planuojama įgyvendinti viešojo ir privataus sektorių partnerystės būdais, viešasis subjektas Lietuvos Respublikos Vyriausybės nustatyta viešojo ir privataus sektorių partnerystės projektų rengimo ir įgyvendinimo tvarka rengia viešojo ir privataus sektorių partnerystės – koncesijos arba valdžios ir privataus subjektų partnerystės – projektą.
7. Viešieji subjektai, atlikdami privataus subjekto atrankos procedūras ir vykdydami sudarytas viešojo ir privataus sektorių partnerystės sutartis, turi užtikrinti, kad būtų laikomasi lygiateisiškumo, nediskriminavimo, abipusio pripažinimo, proporcingumo, efektyvumo ir skaidrumo principų.

Cited law (Lietuvos Respublikos investicijų įstatymas): there is no heading „15^3 straipsnis“ in the law today.
Straipsnio „15^3 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 14, 15, 15^1, 15^2, 15^4, 15^5, 15^6, 15^7, 15^8, 16 (iš viso antraščių: 25).

### 6e898a1b33a4
Tool says: the cited place does not exist in the same law.
Details: „15^3 straipsnyje“ → Lietuvos Respublikos investicijų įstatymas 15^3
Reference: „15^3 straipsnyje“ at 15^1 str. 2 d. 2 p.

### a2ca8fe2670e
Tool says: the cited place does not exist in the same law.
Details: „15^3 straipsnio 2 dalies 1 punkte“ → Lietuvos Respublikos investicijų įstatymas 15^3
Reference: „15^3 straipsnio 2 dalies 1 punkte“ at 15^1 str. 3 d. 1 p.

### 9aa00c12bf6e
Tool says: the cited place does not exist in the same law.
Details: „15^3 straipsnio 2 dalies 2 punkte“ → Lietuvos Respublikos investicijų įstatymas 15^3
Reference: „15^3 straipsnio 2 dalies 2 punkte“ at 15^1 str. 4 d. 1 p.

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

---

## Lietuvos Respublikos saugomų teritorijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
34 straipsnis. Kompensacijos už įgyvendinant šį įstatymą nustatytus veiklos apribojimus ir įsipareigojimus pagal apsaugos sutartis
1. Už įgyvendinant šį įstatymą nustatytus veiklos apribojimus išmokamos vienkartinės arba kasmetinės kompensacijos.
2. Vienkartinės kompensacijos išmokamos:
1) privataus miško savininkams, kurie yra sudarę apsaugos sutartį ir kurių miško valdose draudžiama kirsti brandžius medynus arba reikalaujama dalį kirstinų medžių palikti ar atsiranda kitų ūkinės veiklos apribojimų. Kompensuojamos pajamos, kurios galėjo būti gautos pardavus medieną rinkoje, atimant iš jų vidutines medienos ruošos sąnaudas. Kompensacija apskaičiuojama taikant vidutines medienos rinkos kainas ir vidutines medienos ruošos sąnaudas tais metais, kai privataus miško savininkas pateikia prašymą apskaičiuoti ir išmokėti kompensaciją. Kartu kompensuojamos ir miškotvarkos projekto, reikalingo kompensacijai apskaičiuoti, parengimo išlaidos;
>>> 2) privačios žemės savininkams ir valstybinės žemės nuomininkams, valdantiems žemės sklypus, kuriems iki saugomos teritorijos įsteigimo, esamos saugomos teritorijos ribų pakeitimo ar veiklos esamoje saugomoje teritorijoje reglamentavimo pakeitimo buvo pradėti rengti ar parengti teritorijų planavimo dokumentai ar ūkinės veiklos projektai, kurie nebegalės būti patvirtinti, arba anksčiau patvirtinti dokumentai ar ūkinės veiklos projektai negalės būti toliau įgyvendinami, arba turės būti keičiami dėl nustatytų naujų veiklos saugomoje teritorijoje apribojimų. Šiuo atveju kompensuojamos teritorijų planavimo dokumentų ir ūkinės veiklos projektų rengimo, jų keitimo išlaidos, taip pat likviduojamų objektų atkuriamoji turto vertė, atimant toliau naudoti tinkamo turto vertę (vertes apskaičiuojant Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka).
3. Kasmetinės kompensacijos mokamos:
1) privataus miško savininkams, kurių miško valdose vėlesniam laikui atidedamas brandžių medynų kirtimas arba reikalaujama dalį kirstinų medžių laikinai palikti neiškirst […]
2) žemės ūkio veiklos subjektams, kai jie iš žemės sklypų, patenkančių į tokias saugomas teritorijas, gauna mažesnes pajamas. Šiuo atveju kompensuojama kasmet prarandamų  […]
4. Kompensacijos nemokamos už veiklos apribojimus, nustatytus bendrosios ekologinės apsaugos zonose, išskyrus atvejus, kai, įsteigus konservacinės apsaugos prioriteto, at […]
5. Kompensacijų lėšų šaltiniai:
1) Kompensacija mokama iš valstybės biudžeto, kai saugomą teritoriją įsteigia, esamos saugomos teritorijos statusą pakeičia, veiklos apribojimus nustato arba pakeičia val […]
2) Kompensacija mokama iš savivaldybės biudžeto lėšų, kai saugomą teritoriją įsteigia, esamos saugomos teritorijos statusą pakeičia, veiklos apribojimus nustato arba pake […]
3) Kompensacijos teisės aktų nustatyta tvarka gali būti mokamos iš Europos Sąjungos fondų arba kitų finansavimo šaltinių lėšų.
4) Kompensacijos gali būti mokamos iš suinteresuotų pagerinti aplinkos kokybę ir išsaugoti saugomas vertybes tikslinių juridinių, fizinių asmenų ir subjektų, neturinčių j […]
6. Kompensacijos gali būti išmokamos iš skirtingų finansavimo šaltinių lėšų, tačiau tuo pačiu metu kompensacijos už tuos pačius veiklos konkrečiame žemės sklype apribojim […]
7. Kompensacijų už įgyvendinant šį įstatymą nustatytus veiklos apribojimus apskaičiavimo ir išmokėjimo tvarką, kompensacijas išmokančias institucijas nustato Vyriausybė.  […]
8. Šiame straipsnyje nustatytas teisinis reglamentavimas taip pat taikomas kompensuojant už apribojimus, kurie šio įstatymo nustatytais atvejais nustatomi su žemės, esanč […]
9. Privačios žemės savininkui sudarius terminuotą 30 metų apsaugos sutartį dėl privačios saugomos vietovės nustatymo prioritetiniuose plotuose, nustatytuose šio įstatymo  […]
10. Privačios žemės savininkui sudarant apsaugos sutartį dėl privačios saugomos vietovės nustatymo prioritetiniuose plotuose, nustatytuose 10 straipsnyje nustatyta tvarka […]
11. Privačios žemės savininkas gali nuspręsti nutraukti apsaugos sutartį dėl privačios saugomos vietovės. Tokiu atveju žemės savininkas privalo grąžinti jam išmokėtą vien […]
12. Jeigu dėl žemės savininko kaltės sunaikinamos gamtos vertybės privačioje saugomoje vietovėje, kompensaciją išmokėjusi institucija imasi veiksmų dėl išmokėtos kompensa […]
13. Apsaugos sutartis dėl privačios saugomos vietovės gali būti nutraukiama šalių sutarimu dėl to, kad gamtos vertybės sunyko neatkuriamai dėl natūralių gamtinių procesų  […]
14. Apsaugos sutartis dėl privačios saugomos vietovės gali būti nutraukiama vienašališkai Valstybinės saugomų teritorijų tarnybos vadovo administraciniu sprendimu, kai pr […]
15. Apsaugos sutartis dėl privačios saugomos vietovės gali būti nutraukiama vienašališkai privačios žemės savininko sprendimu, jeigu Valstybinė saugomų teritorijų tarnyba […]
DEVINTASIS SKIRSNIS
ŽALOS ATLYGINIMAS

### 0527f0c67909
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
247 straipsnis. Ministras Pirmininkas ir ministrai, taip pat
¶1 teisėjai negali būti patraukti baudžiamojon atsakomybėn, suimti,
¶2 negali būti kitaip suvaržyta jų laisvė be išankstinio Seimo
¶3 sutikimo, o tarp Seimo sesijų - be išankstinio Respublikos
¶4 Prezidento sutikimo.
¶5 Jeigu yra Lietuvos Respublikos generalinio prokuroro
¶6 teikimas dėl Ministro Pirmininko, ministro ar teisėjo patraukimo
¶7 baudžiamojon atsakomybėn, sudaroma tyrimo komisija ir atliekami
>>> ¶8 kiti veiksmai pagal šio statuto [[147 ir 148 straipsnius]].
¶9 29 skirsnis. Paklausimai

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „147 straipsnis“ in the law today.
Straipsnio „147 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 27).

### 39ac7217758e
Tool says: the cited place does not exist in the same law.
Details: „147 ir 148 straipsnius“ → Lietuvos Respublikos Seimo statutas 147
Reference: „147 ir 148 straipsnius“ at 247 str. 2 d.

---

## Lietuvos Respublikos koncesijų įstatymas
Citing article, whole:
25 straipsnis. Saugaus elektroninio parašo reikalavimai
1. Saugus elektroninis parašas, patvirtintas galiojančiu kvalifikuotu sertifikatu, priimamas šiomis sąlygomis:
1) ekonominės veiklos vykdytojo dokumentams pateikti skirtos elektroninės priemonės sudaro galimybes techniškai tvarkyti reikalaujamą saugaus elektroninio parašo formatą, nustatytą 2011 m. vasario 25 d. Komisijos sprendime 2011/130/ES, kuriuo nustatomi būtinieji dokumentų, kompetentingų institucijų pasirašomų elektroniniu būdu pagal Europos Parlamento ir Tarybos direktyvą 2006/123/EB dėl paslaugų vidaus rinkoje, tarptautinio tvarkymo reikalavimai (OL 2011 L 53, p. 66). Jeigu ekonominės veiklos vykdytojo dokumentai pateikiami kitokiu elektroninio parašo formatu, į elektroninio parašo arba elektroninio dokumento laikmeną turi būti įtraukta informacija apie esamas patvirtinimo galimybes, kuriomis naudodamasi suteikiančioji institucija turi galėti internetu, neatlygintinai ir asmenims, kuriems pateikiamų dokumentų kalba nėra gimtoji, suprantamu būdu patvirtinti gautą elektroninį parašą kaip saugų elektroninį parašą, patvirtintą kvalifikuotu sertifikatu;
2) jeigu ekonominės veiklos vykdytojo dokumentai pasirašyti saugiu elektroniniu parašu, patvirtintu galiojančiu kvalifikuotu sertifikatu, kurį išdavė sertifikavimo paslaugų teikėjas, įtrauktas į patikimą sąrašą, sudarytą 2009 m. spalio 16 d. Europos Komisijos sprendimu Nr. 2009/767/EB, kuriuo nustatomos priemonės pagal Europos Parlamento ir Tarybos direktyvą 2006/123/EB dėl paslaugų vidaus rinkoje nustatomos priemonės procedūroms, atliekamoms naudojantis elektroninėmis priemonėmis ir kontaktinių centrų paslaugomis, palengvinti (OL 2009 L 274, p. 36), jokie papildomi reikalavimai nekeliami.
>>> 2. Jeigu suteikiančioji institucija prašo iš ekonominės veiklos vykdytojo saugaus elektroninio parašo pagal šio įstatymo 24 straipsnio 9 punktą, parašas turi būti patvirtintas galiojančiu kvalifikuotu sertifikatu ir turi atitikti Lietuvos Respublikos elektroninio parašo įstatymo nustatytus reikalavimus.

### cc2b3d4c420f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-05-09: Lietuvos Respublikos elektroninio parašo įstatymas
Register: the cited law is not in force since 2018-05-09.

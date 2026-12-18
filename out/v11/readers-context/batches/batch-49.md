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

## Lietuvos Respublikos probacijos įstatymas
Citing article, whole:
22 straipsnis. Probuojamųjų elgesio kontrolė
1. Probuojamųjų elgesio kontrolę sudaro:
1) individualus prevencinis darbas;
2) probuojamiesiems nustatytų probacijos sąlygų vykdymo tikrinimas;
3) dokumentų ir informacijos, reikalingų probacijos sąlygų įvykdymui užtikrinti, rinkimas;
4) probuojamiesiems teismo paskirtos Lietuvos Respublikos baudžiamojo kodekso 72^1 straipsnyje nustatytos baudžiamojo poveikio priemonės, 75 straipsnio 5 dalies 7, 8, 9 punktuose nustatytų pareigų, 87 straipsnio 2 dalies 1 punkte ir 3 dalies 4 ir 5 punktuose nustatytų pareigų ir draudimų, šio įstatymo 15 straipsnio 1 dalies 4 ir 6 punktuose nustatytų pareigų ir intensyvios priežiūros vykdymo stebėjimas elektroninio stebėjimo priemonėmis;
>>> 5) probuojamiesiems teismo paskirtos Baudžiamojo kodekso [[75 straipsnio 5 dalies 10 punkte]] nustatytos pareigos, taip pat šio įstatymo 15 straipsnio 1 dalies 5 punkte ir 27 straipsnio 2 punkte nustatytos pareigos ir draudimo vykdymo tikrinimas specialiosiomis techninėmis priemonėmis;
6) kitos įstatymuose nustatytos priemonės.
2. Elektroninio stebėjimo ir specialiosiomis techninėmis priemonėmis galima stebėti ir tikrinti ne tik šio straipsnio 1 dalies 4 ir 5 punktuose nurodytų probacijos sąlygų vykdymą, jeigu taip būtų užtikrinta efektyvesnė probuojamųjų elgesio kontrolė.
3. Probuojamieji, kurių probacijos sąlygų vykdymas stebimas elektroninio stebėjimo priemonėmis, turi laikytis šio įstatymo 26 straipsnio 1, 4, 5 ir 6 punktuose nustatytų pareigų ir šio įstatymo 27 straipsnio 1 punkte nustatyto draudimo.
4. Probuojamojo atsisakymas arba nesutikimas, kad jam nustatytų pareigų ir draudimų vykdymas būtų kontroliuojamas elektroninio stebėjimo priemonėmis ir specialiosiomis techninėmis priemonėmis, taip pat tokių priemonių tyčinis sugadinimas prilyginamas vengimui vykdyti probacijos sąlygas.
5. Probuojamųjų elgesio kontrolės tvarką nustato probacijos tarnybos direktorius.

Cited law (Baudžiamasis kodeksas), 75 straipsnis today:
75 straipsnis. Bausmės vykdymo atidėjimas
1. Asmeniui, nuteistam arešto bausme, teismas gali atidėti paskirtos bausmės vykdymą nuo trijų mėnesių iki vienerių metų. Atidėdamas paskirtos arešto bausmės vykdymą, teismas gali paskirti nuteistajam intensyvią priežiūrą – nuteistojo buvimo vietos pagal nustatytą laiką kontrolę elektroninio stebėjimo priemonėmis. Šiuo atveju nuteistojo buvimo vietą ir laiką nustato teismas. Teismas taip pat paskiria nuteistajam vieną ar kelias tarpusavyje suderintas šio kodekso IX skyriuje numatytas baudžiamojo poveikio priemones ir (ar) šio straipsnio 5 ir 6 dalyse nustatytas pareigas.
2. Asmeniui, nuteistam laisvės atėmimu ne daugiau kaip šešeriems metams už dėl neatsargumo padarytus nusikaltimus arba ne daugiau kaip ketveriems metams už vieną ar kelis nesunkius ar apysunkius tyčinius nusikaltimus, teismas gali atidėti paskirtos bausmės vykdymą nuo vienerių iki trejų metų.
3. Asmeniui, nuteistam laisvės atėmimu daugiau kaip šešeriems metams už dėl neatsargumo padarytus nusikaltimus arba daugiau kaip ketveriems metams už vieną ar kelis nesunkius ar apysunkius tyčinius nusikaltimus, arba ne daugiau kaip penkeriems metams už sunkų nusikaltimą, išskyrus sunkius nusikaltimus, numatytus šio kodekso XV, XVI, XVIII, XX, XXI, XXIII, XXXIII, XXXV, XXXVII, XLII ir XLIV skyriuose, teismas gali iš dalies atidėti paskirtos bausmės vykdymą. Iš dalies atidėdamas bausmės vykdymą, teismas nustato po teismo nuosprendžio įsiteisėjimo nedelsiant atliktinos laisvės atėmimo bausmės dalį, kuri negali būti trumpesnė kaip šeši mėnesiai ir ilgesnė kaip dveji metai, taip pat nuo vienerių iki trejų metų likusios neatliktos bausmės vykdymo atidėjimo terminą.
4. Asmeniui, nuteistam laisvės atėmimu už dėl neatsargumo padarytus nusikaltimus arba už vieną ar kelis nesunkius, apysunkius ar sunkius tyčinius nusikaltimus, teismas, remdamasis šio kodekso 54 straipsnio 3 dalimi, gali visiškai arba iš dalies atidėti paskirtos bausmės vykdymą nuo vienerių iki trejų metų.
5. Bausmės vykdymas pagal šio straipsnio 1, 2, 3 ir 4 dalis gali būti atidėtas, jeigu teismas nusprendžia, kad yra pakankamas pagrindas manyti, kad bausmės tikslai bus pasiekti be realaus bausmės atlikimo arba asmeniui atlikus tik jos dalį.
6. Atidėdamas bausmės vykdymą pagal šio straipsnio 2, 3 ir 4 dalis, teismas gali paskirti nuteistajam šio straipsnio 1 dalyje numatytą intensyvią priežiūrą. Teismas taip pat paskiria nuteistajam vieną ar kelias tarpusavyje suderintas šio kodekso IX skyriuje numatytas baudžiamojo poveikio priemones ir (ar) šias pareigas:
1) atsiprašyti nukentėjusio asmens;
2) teikti nukentėjusiam asmeniui pagalbą, kol šis gydosi;
3) gydytis priklausomybės ligas, kai nuteistasis sutinka;
4) auklėti ir prižiūrėti savo nepilnamečius vaikus, rūpintis jų sveikata, išlaikyti juos;
5) pradėti dirbti arba mokytis, tęsti darbą ar mokslą;
6) dalyvauti elgesio pataisos programoje;
7) neišeiti iš namų tam tikru laiku, jeigu tai nesusiję su darbu arba mokymusi;
8) neišvykti už gyvenamosios vietos miesto (rajono) ribų be nuteistojo priežiūrą vykdančios institucijos leidimo;
9) nesilankyti tam tikrose vietose arba nebendrauti su tam tikrais asmenimis ar asmenų grupėmis;
10) nevartoti psichiką veikiančių medžiagų;
11) neturėti, nenaudoti, neįsigyti tam tikrų daiktų arba neužsiimti tam tikra veikla.
7. Teismas asmeniui gali paskirti kitas baudžiamajame įstatyme nenumatytas pareigas, kurios, teismo nuomone, turėtų teigiamos įtakos nuteistojo elgesiui.
8. Skirdamas šio kodekso IX skyriuje numatytas baudžiamojo poveikio priemones ir (ar) šio straipsnio 6 ir 7 dalyse numatytas pareigas, teismas nustato laiką, per kurį nuteistasis privalo jas įvykdyti.
9. Skirdamas arešto arba laisvės atėmimo bausmę ir šio straipsnio 1, 2 ir 3 dalyse nustatyta tvarka neatidėdamas bausmės vykdymo, teismas privalo motyvuoti savo sprendimą.
10. Bausmės vykdymo atidėjimo vykdymo tvarką ir sąlygas nustato Lietuvos Respublikos probacijos įstatymas.

### e3d30059dfc0
Tool says: the cited place does not exist in the other law.
Details: „75 straipsnio 5 dalies 10 punkte“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 75 str. 5 d. 10 p.
Reference: „75 straipsnio 5 dalies 10 punkte“ at 22 str. 1 d. 5 p.

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo
Citing article, whole:
40 straipsnis. Sprendimo dėl kardomosios priemonės pripažinimas Lietuvos Respublikoje
1. Kitos Europos Sąjungos valstybės narės kompetentingos institucijos baudžiamojo proceso metu priimtą ir Lietuvos Respublikai perduotą sprendimą dėl kardomosios priemonės Lietuvos Respublikoje nuolatinę gyvenamąją vietą turinčiam ir į Lietuvos Respubliką sutikusiam grįžti asmeniui kuo greičiau, bet ne vėliau kaip per dvidešimt darbo dienų nuo šio sprendimo gavimo dienos, nutarimu pripažįsta asmens, dėl kurio priimtas šis sprendimas, gyvenamosios vietos apygardos prokuratūros prokuroras. Pripažindamas sprendimą dėl kardomosios priemonės prokuroras parenka ir paskiria vieną ar kelias iš Lietuvos Respublikos baudžiamojo proceso kodekse nurodytų kardomųjų priemonių (išskyrus suėmimą, intensyvią priežiūrą, namų areštą ir įpareigojimą gyventi skyrium nuo nukentėjusiojo ir (ar) nesiartinti prie nukentėjusiojo arčiau nei nustatytu atstumu), kurios labiausiai atitinka kitos Europos Sąjungos valstybės narės kompetentingos institucijos sprendime dėl kardomosios priemonės nurodytus įpareigojimus ir (ar) draudimus, tačiau negali būti už juos griežtesnės.
2. Kitos Europos Sąjungos valstybės narės kompetentingos institucijos prašymu Lietuvos Respublikoje šiame straipsnyje nustatyta tvarka gali būti pripažįstamas ir vykdomas sprendimas dėl kardomosios priemonės, kuriuo kardomoji priemonė paskirta ir Lietuvos Respublikoje nuolatinės gyvenamosios vietos neturinčiam asmeniui, jeigu to prašo šis asmuo ir prokuroras sutinka perimti sprendimo dėl kardomosios priemonės vykdymą. Prokuroras paprastai sutinka perimti sprendimo dėl kardomosios priemonės vykdymą, jeigu įtariamasis, kaltinamasis ar nuteistasis Lietuvos Respublikoje mokosi, dirba arba sudarė darbo sutartį, čia yra jo šeimos nario gyvenamoji vieta arba yra kitų svarbių priežasčių, dėl kurių tikslinga perimti sprendimo dėl kardomosios priemonės vykdymą. Šioje dalyje nurodytais atvejais sprendimą pripažinti kardomąją priemonę priima Lietuvos Respublikos generalinės prokuratūros prokuroras.
3. Jeigu reikalinga paskirti kardomąją priemonę – intensyvią priežiūrą ar namų areštą arba reikalinga laikinai nušalinti įtariamąjį nuo pareigų ar laikinai sustabdyti teisę užsiimti tam tikra veikla, prokuroras su atitinkamu prašymu kreipiasi į ikiteisminio tyrimo teisėją, kuris patvirtina prokuroro nutarimą pripažinti sprendimą dėl kardomosios priemonės ir ta pačia nutartimi paskiria intensyvią priežiūrą ar namų areštą arba laikiną nušalinimą nuo pareigų ar laikiną teisės užsiimti tam tikra veikla sustabdymą. Ikiteisminio tyrimo teisėjas prokuroro nutarimą pripažinti sprendimą dėl kardomosios priemonės gali atsisakyti patvirtinti tik nustatęs šio straipsnio 4 dalyje nurodytas aplinkybes.
4. Prokuroras atsisako pripažinti kitos Europos Sąjungos valstybės narės kompetentingos institucijos sprendimą dėl kardomosios priemonės, jeigu:
1) gautas liudijimas yra neišsamus arba akivaizdžiai neatitinka sprendimo dėl kardomosios priemonės ir nebuvo papildytas ar ištaisytas per prokuroro nustatytą terminą, arba jis nėra išverstas į lietuvių kalbą;
2) sprendimas dėl kardomosios priemonės perduotas Lietuvos Respublikai be asmens, dėl kurio šis sprendimas priimtas, prašymo arba asmuo nesutiko sugrįžti į Lietuvos Respubliką;
>>> 3) sprendime dėl kardomosios priemonės nurodyti įpareigojimai ar draudimai neatitinka šio įstatymo [[2 straipsnio 7 dalyje]] nurodytų kriterijų;
4) sprendimo dėl kardomosios priemonės pripažinimas ir vykdymas pažeistų ne bis in idem principą;
5) sprendimas dėl kardomosios priemonės priimtas dėl nusikalstamos veikos, kuri pagal Lietuvos Respublikos baudžiamąjį kodeksą nėra laikoma nusikaltimu ar baudžiamuoju nusižengimu;
6) sprendimas dėl kardomosios priemonės susijęs su veika, dėl kurios gali būti taikomi Lietuvos Respublikos baudžiamieji įstatymai, ir yra suėję Lietuvos Respublikos baudžiamojo kodekso 95 straipsnyje numatyti apkaltinamojo nuosprendžio priėmimo senaties ar 96 straipsnyje numatyti apkaltinamojo nuosprendžio vykdymo senaties terminai;
7) asmuo, dėl kurio priimtas sprendimas dėl kardomosios priemonės, pagal tarptautinės teisės normas ar Lietuvos Respublikos įstatymus naudojasi imunitetu nuo baudžiamosios atsakomybės;
8) asmuo, dėl kurio priimtas sprendimas dėl kardomosios priemonės, nusikalstamos veikos padarymo metu nebuvo sulaukęs amžiaus, nuo kurio pagal Lietuvos Respublikos baudžiamąjį kodeksą galima baudžiamoji atsakomybė už jo padarytą nusikalstamą veiką;
9) yra Lietuvos Respublikos baudžiamojo kodekso 9^1 straipsnyje nurodyti pagrindai atsisakyti pagal Europos arešto orderį perduoti asmenį sprendimą dėl kardomosios priemonės priėmusiai valstybei narei, jeigu pažeidus kardomąją priemonę toks orderis būtų išduotas.
5. Prieš priimdamas nutarimą atsisakyti pripažinti sprendimą dėl kardomosios priemonės šio straipsnio 4 dalies 1–4 punktuose nurodytais atvejais, prokuroras tinkamu būdu konsultuojasi su kitos Europos Sąjungos valstybės narės kompetentinga institucija ir prireikus prašo jos per nustatytą terminą pateikti papildomus paaiškinimus ar kitą reikalingą papildomą informaciją. Jeigu per nustatytą terminą reikalinga informacija nėra gaunama, prokuroras priima nutarimą atsisakyti pripažinti sprendimą dėl kardomosios priemonės. Prireikus gauti papildomos informacijos, prokuroras gali kreiptis į kitos Europos Sąjungos valstybės narės kompetentingą instituciją ir kitais atvejais.
6. Prokuroras apie priimtą nutarimą pripažinti sprendimą dėl kardomosios priemonės ir paskirti Lietuvos Respublikos baudžiamojo proceso kodekse numatytas kardomąsias priemones ar kitas procesines prievartos priemones arba nutarimą atsisakyti pripažinti sprendimą dėl kardomosios priemonės nedelsdamas, bet ne vėliau kaip kitą darbo dieną, informuoja asmenį, dėl kurio priimtas šis sprendimas, ir kitos Europos Sąjungos valstybės narės kompetentingą instituciją.
7. Prokuroro nutarimą pripažinti sprendimą dėl kardomosios priemonės ir paskirti Lietuvos Respublikos baudžiamojo proceso kodekse numatytas kardomąsias priemones ar kitas procesines prievartos priemones arba nutarimą atsisakyti pripažinti sprendimą dėl kardomosios priemonės asmuo, dėl kurio priimtas šis sprendimas, ar jo gynėjas gali apskųsti Lietuvos Respublikos baudžiamojo proceso kodekso 63 straipsnyje nustatyta tvarka. Šio straipsnio 3 dalyje nurodytos ikiteisminio tyrimo teisėjo nutartys patvirtinti ar atsisakyti patvirtinti prokuroro nutarimą pripažinti sprendimą dėl kardomosios priemonės gali būti skundžiamos aukštesniajam teismui Lietuvos Respublikos baudžiamojo proceso kodekso X dalyje nustatyta tvarka. Prokuroras apie skundo padavimą ir numatomą skundo nagrinėjimo trukmę, taip pat apie skundo nagrinėjimo rezultatus informuoja kitos Europos Sąjungos valstybės narės kompetentingą instituciją.

Cited law (Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažini), 2 straipsnis today:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Alternatyvioji bausmė – su laisvės atėmimu nesusijusi bausmė ar kita poveikio priemonė, kurią sudaro nuteistajam paskirtas vienas arba keli įpareigojimai ir (ar) draud […]
2. Apsaugos priemonė – baudžiamojo proceso metu, vadovaujantis Lietuvos Respublikos baudžiamojo proceso kodekso 132^1 straipsniu, Lietuvos Respublikos baudžiamojo kodekso […]
3. Europos apsaugos orderis – sprendimas dėl saugomo asmens apsaugos priemonės, priimamas to asmens prašymu, siekiant toliau užtikrinti jo apsaugą kitoje Europos Sąjungos […]
4. Europos tyrimo orderis – prokuroro, teismo ar kitos kompetentingos teisminės institucijos priimtas arba patvirtintas sprendimas dėl proceso veiksmų, kuriais siekiama s […]
5. Gyvenamoji vieta – Lietuvos Respublikos civilinio kodekso 2.16 straipsnyje nurodyta fizinio asmens gyvenamoji vieta.
6. Liudijimas – nustatytos formos dokumentas, kuriuo liudijamas prašymas dėl teismo ar kitos kompetentingos institucijos sprendimo (nuosprendžio, nutarties, nutarimo) pri […]
7. Paskirtoji įmonė – juridinio asmens statusą turinti įmonė, Europos Sąjungos valstybėje narėje, dalyvaujančioje taikant šio įstatymo 86^1 straipsnio 2 dalyje nurodytą teisinę priemonę, įsisteigusio paslaugų teikėjo raštu paskirta veikti šio įstatymo 86^1 straipsnio 1 dalyje ir 86^2 straipsnio 1 dalyje nurodytais tikslais.
8. Paslaugų teikėjas – fizinis ar juridinis asmuo, kuris teikia vieną ar kelias iš šių paslaugų (išskyrus Lietuvos Respublikos paslaugų įstatymo 1 straipsnio 3 dalies 2 p […]
1) elektroninių ryšių paslaugas, kaip apibrėžta Lietuvos Respublikos elektroninių ryšių įstatymo 3 straipsnio 17 dalyje;
2) interneto domenų vardų ir interneto protokolo (IP) numeravimo paslaugas, pavyzdžiui, IP adresų suteikimo, domenų vardų registro, domenų vardų registruotojo ir su domen […]
3) kitas informacinės visuomenės paslaugas, kaip apibrėžta Lietuvos Respublikos elektroninių ryšių įstatymo 3 straipsnio 27 dalyje, kurias teikiant sudaromos sąlygos jų n […]
9. Paslaugų teikimas Europos Sąjungoje – sąlygų sudarymas Europos Sąjungos valstybės narės fiziniams arba juridiniams asmenims naudotis šio straipsnio 8 dalyje išvardytom […]
10. Paslaugų teikimas Europos Sąjungos valstybės narės teritorijoje – sąlygų sudarymas Europos Sąjungos valstybės narės fiziniams arba juridiniams asmenims naudotis šio s […]
11. Pavojingas asmuo – fizinis asmuo, kuriam nustatytas vienas ar keli Lietuvos Respublikos baudžiamojo proceso kodekso 132^1 straipsnyje, Lietuvos Respublikos baudžiamoj […]
12. Priežiūros valstybė – Europos Sąjungos valstybė narė, kuriai perduotas teismo sprendimas dėl probacijos, dėl su laisvės atėmimu nesusijusios bausmės arba dėl kardomųj […]
13. Probacijos priemonė – nuteistajam paskirti vienas ar keli įpareigojimai ir (ar) draudimai, taikomi vietoj laisvės atėmimo bausmės ar kitos su laisvės atėmimu susijusi […]
14. Saugomas asmuo – fizinis asmuo, kuriam taikoma apsauga, remiantis paskirta apsaugos priemone.
15. Socialinė reabilitacija – visuma socialinių, psichologinių, teisinių, pedagoginių priemonių, kuriomis siekiama užtikrinti nuteistojo sėkmingą reintegraciją į visuomen […]
16. Sprendimas dėl kardomosios priemonės – baudžiamojo proceso metu priimtas sprendimas, kuriuo kaip įtariamojo, kaltinamojo ar nuteistojo suėmimo (kardomojo kalinimo) al […]
1) įpareigojimas informuoti sprendimą dėl kardomosios priemonės vykdančios valstybės kompetentingą instituciją apie visus gyvenamosios vietos pakeitimus;
2) draudimas lankytis tam tikrose sprendimą dėl kardomosios priemonės priėmusios arba jį vykdančios valstybės vietovėse, vietose ar nurodytuose regionuose;
3) įpareigojimas būti tam tikroje vietoje tam tikru laiku;
4) įpareigojimas ar draudimas, kuriuo apribojamas išvykimas iš sprendimą dėl kardomosios priemonės vykdančios valstybės teritorijos;
5) įpareigojimas nustatytu laiku užsiregistruoti nurodytoje institucijoje;
6) įpareigojimas vengti kontaktų su konkrečiais asmenimis, susijusiais su įtariama nusikalstama veika;
7) draudimas užsiimti tam tikra veikla, susijusia su įtariama nusikalstama veika;
8) draudimas vairuoti transporto priemonę;
9) įpareigojimas sumokėti tam tikrą piniginį užstatą arba suteikti kitos rūšies garantiją, kuri gali būti sumokama nustatytomis dalimis arba visa iš karto.
17. Sprendimas dėl laisvės atėmimo bausmės – baudžiamojo proceso metu teismo priimtas galutinis nuosprendis ar kitas sprendimas, kuriuo nuteistajam paskirta laisvės atėmi […]
18. Sprendimas dėl probacijos – teismo priimtas galutinis nuosprendis ar remiantis šiuo nuosprendžiu kompetentingos institucijos priimtas galutinis sprendimas, kuriuo nut […]
19. Sprendimas dėl su laisvės atėmimu nesusijusios bausmės – baudžiamojo proceso metu teismo priimtas galutinis nuosprendis ar kitas sprendimas, kuriuo nuteistajam paskir […]
1) laisvės atėmimo bausmė ar kita su laisvės atėmimu susijusi priemonė, tačiau nuteistasis buvo lygtinai paleistas iš laisvės atėmimo vietų įstaigos remiantis šiuo sprend […]
2) laisvės atėmimo bausmė ar kita su laisvės atėmimu susijusi priemonė, kurios vykdymas buvo visiškai ar iš dalies atidėtas remiantis šiuo sprendimu arba vėlesniu sprendi […]
3) laisvės atėmimo bausmė ar kita su laisvės atėmimu susijusi priemonė, nuo kurios nuteistasis buvo lygtinai atleistas prieš terminą remiantis šiuo sprendimu arba vėlesni […]
4) alternatyvioji bausmė.
20. Sprendimas konfiskuoti turtą – kaip tai apibrėžta Reglamento (ES) 2018/1805 2 straipsnio 2 dalyje.
21. Teisinis atstovas – fizinis arba juridinis asmuo, trečiojoje valstybėje arba Europos Sąjungos valstybėje narėje, nedalyvaujančioje taikant šio įstatymo 86^1 straipsni […]
22. Turto (arba įrodymų) arešto aktas – procesinis dokumentas, išduodamas pagal Pamatinį sprendimą 2003/577/TVR siekiant laikinai apsaugoti daiktus, dokumentus ar kitą tu […]
23. Turto arešto aktas – kaip tai apibrėžta Reglamento (ES) 2018/1805 2 straipsnio 1 dalyje.
24. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Reglamente (ES) 2023/1543.
II SKYRIUS
SPRENDIMŲ DĖL LAISVĖS ATĖMIMO BAUSMĖS PRIPAŽINIMAS IR VYKDYMAS LIETUVOS RESPUBLIKOJE

OLDER EDITION (2017-06-15) of the cited article:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Alternatyvioji bausmė – su laisvės atėmimu nesusijusi bausmė ar kita poveikio priemonė, kurią sudaro nuteistajam paskirtas vienas arba keli įpareigojimai ir (ar) draud […]
2. Apsaugos priemonė – baudžiamojo proceso metu, vadovaujantis Lietuvos Respublikos baudžiamojo proceso kodekso 132^1 straipsniu, Lietuvos Respublikos baudžiamojo kodekso […]
3. Europos apsaugos orderis – sprendimas dėl saugomo asmens apsaugos priemonės, priimamas to asmens prašymu, siekiant toliau užtikrinti jo apsaugą kitoje Europos Sąjungos […]
4. Europos tyrimo orderis – prokuroro, teismo ar kitos kompetentingos teisminės institucijos priimtas arba patvirtintas sprendimas dėl proceso veiksmų, kuriais siekiama s […]
5. Gyvenamoji vieta – Lietuvos Respublikos civilinio kodekso 2.16 straipsnyje nurodyta fizinio asmens gyvenamoji vieta.
6. Liudijimas – nustatytos formos dokumentas, kuriuo liudijamas prašymas dėl teismo ar kitos kompetentingos institucijos sprendimo (nuosprendžio, nutarties, nutarimo) pri […]
7. Pavojingas asmuo – fizinis asmuo, kuriam nustatytas vienas ar keli Lietuvos Respublikos baudžiamojo proceso kodekso 132^1 straipsnyje, Lietuvos Respublikos baudžiamojo kodekso 72^1 straipsnyje, Lietuvos Respublikos apsaugos nuo smurto artimoje aplinkoje įstatymo 5 straipsnyje nurodyti draudimai ir (ar) įpareigojimai.
8. Priežiūros valstybė – Europos Sąjungos valstybė narė, kuriai perduotas teismo sprendimas dėl probacijos, dėl su laisvės atėmimu nesusijusios bausmės arba dėl kardomųjų […]
9. Probacijos priemonė – nuteistajam paskirti vienas ar keli įpareigojimai ir (ar) draudimai, taikomi vietoj laisvės atėmimo bausmės ar kitos su laisvės atėmimu susijusio […]
10. Saugomas asmuo – fizinis asmuo, kuriam taikoma apsauga, remiantis paskirta apsaugos priemone.
11. Socialinė reabilitacija – visuma socialinių, psichologinių, teisinių, pedagoginių priemonių, kuriomis siekiama užtikrinti nuteistojo sėkmingą reintegraciją į visuomen […]
12. Sprendimas dėl kardomosios priemonės – baudžiamojo proceso metu priimtas sprendimas, kuriuo kaip įtariamojo, kaltinamojo ar nuteistojo suėmimo (kardomojo kalinimo) al […]
1) įpareigojimas informuoti sprendimą dėl kardomosios priemonės vykdančios valstybės kompetentingą instituciją apie visus gyvenamosios vietos pakeitimus;
2) draudimas lankytis tam tikrose sprendimą dėl kardomosios priemonės priėmusios arba jį vykdančios valstybės vietovėse, vietose ar nurodytuose regionuose;
3) įpareigojimas būti tam tikroje vietoje tam tikru laiku;
4) įpareigojimas ar draudimas, kuriuo apribojamas išvykimas iš sprendimą dėl kardomosios priemonės vykdančios valstybės teritorijos;
5) įpareigojimas nustatytu laiku užsiregistruoti nurodytoje institucijoje;
6) įpareigojimas vengti kontaktų su konkrečiais asmenimis, susijusiais su įtariama nusikalstama veika;
7) draudimas užsiimti tam tikra veikla, susijusia su įtariama nusikalstama veika;
8) draudimas vairuoti transporto priemonę;
9) įpareigojimas sumokėti tam tikrą piniginį užstatą arba suteikti kitos rūšies garantiją, kuri gali būti sumokama nustatytomis dalimis arba visa iš karto.
13. Sprendimas dėl laisvės atėmimo bausmės – baudžiamojo proceso metu teismo priimtas galutinis nuosprendis ar kitas sprendimas, kuriuo nuteistajam paskirta laisvės atėmi […]
14. Sprendimas dėl probacijos – teismo priimtas galutinis nuosprendis ar remiantis šiuo nuosprendžiu kompetentingos institucijos priimtas galutinis sprendimas, kuriuo nut […]
15. Sprendimas dėl su laisvės atėmimu nesusijusios bausmės – baudžiamojo proceso metu teismo priimtas galutinis nuosprendis ar kitas sprendimas, kuriuo nuteistajam paskir […]
1) laisvės atėmimo bausmė ar kita su laisvės atėmimu susijusi priemonė, tačiau nuteistasis buvo lygtinai paleistas iš laisvės atėmimo vietos remiantis šiuo sprendimu arba […]
2) laisvės atėmimo bausmė ar kita su laisvės atėmimu susijusi priemonė, kurios vykdymas buvo visiškai ar iš dalies atidėtas remiantis šiuo sprendimu arba vėlesniu sprendi […]
3) laisvės atėmimo bausmė ar kita su laisvės atėmimu susijusi priemonė, nuo kurios nuteistasis buvo lygtinai atleistas prieš terminą remiantis šiuo sprendimu arba vėlesni […]
4) alternatyvioji bausmė.
16. Turto (arba įrodymų) arešto aktas – procesinis dokumentas, išduodamas siekiant laikinai apsaugoti daiktus, dokumentus ar kitą turtą, kurie galėtų būti konfiskuoti, nu […]
II SKYRIUS
SPRENDIMŲ DĖL LAISVĖS ATĖMIMO BAUSMĖS PRIPAŽINIMAS IR VYKDYMAS LIETUVOS RESPUBLIKOJE

OLDER EDITION (2017-06-15) of the citing provision (40 str. 4 d. 3 p.):
4. Prokuroras atsisako pripažinti kitos Europos Sąjungos valstybės narės kompetentingos institucijos sprendimą dėl kardomosios priemonės, jeigu:
1) gautas liudijimas yra neišsamus arba akivaizdžiai neatitinka sprendimo dėl kardomosios priemonės ir nebuvo papildytas ar ištaisytas per prokuroro nustatytą terminą, arba jis nėra išverstas į lietuvių kalbą;
2) sprendimas dėl kardomosios priemonės perduotas Lietuvos Respublikai be asmens, dėl kurio šis sprendimas priimtas, prašymo arba asmuo nesutiko sugrįžti į Lietuvos Respubliką;
3) sprendime dėl kardomosios priemonės nurodyti įpareigojimai ar draudimai neatitinka šio įstatymo 2 straipsnio 7 dalyje nurodytų kriterijų;
4) sprendimo dėl kardomosios priemonės pripažinimas ir vykdymas pažeistų ne bis in idem principą;
5) sprendimas dėl kardomosios priemonės priimtas dėl nusikalstamos veikos, kuri pagal Lietuvos Respublikos baudžiamąjį kodeksą nėra laikoma nusikaltimu ar baudžiamuoju nusižengimu;
6) sprendimas dėl kardomosios priemonės susijęs su veika, dėl kurios gali būti taikomi Lietuvos Respublikos baudžiamieji įstatymai, ir yra suėję Lietuvos Respublikos baudžiamojo kodekso 95 straipsnyje numatyti apkaltinamojo nuosprendžio priėmimo senaties ar 96 straipsnyje numatyti apkaltinamojo nuosprendžio vykdymo senaties terminai;
7) asmuo, dėl kurio priimtas sprendimas dėl kardomosios priemonės, pagal tarptautinės teisės normas ar Lietuvos Respublikos įstatymus naudojasi imunitetu nuo baudžiamosios atsakomybės;
8) asmuo, dėl kurio priimtas sprendimas dėl kardomosios priemonės, nusikalstamos veikos padarymo metu nebuvo sulaukęs amžiaus, nuo kurio pagal Lietuvos Respublikos baudžiamąjį kodeksą galima baudžiamoji atsakomybė už jo padarytą nusikalstamą veiką;
9) yra Lietuvos Respublikos baudžiamojo kodekso 9^1 straipsnyje nurodyti pagrindai atsisakyti pagal Europos arešto orderį perduoti asmenį sprendimą dėl kardomosios priemonės priėmusiai valstybei narei, jeigu pažeidus kardomąją priemonę toks orderis būtų išduotas.

### c2896379ee92
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 straipsnio 7 dalyje“ veda į  įstatymas dėl Europos Sąjungos valstybių narių sprendimų ba 2 str. 7 d., bet tekstas, kuris ten buvo 2017-06-15 redakcijoje, dabar yra 2 str. 11 d.
Reference: „2 straipsnio 7 dalyje“ at 40 str. 4 d. 3 p.

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
53 straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Pranešimo dėl naujai nustatytų ir (ar) pasikeitusių (panaikintų) sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų žymos padarymo ir (ar) prašymo įrašyti šias zonas į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą per įstatymuose nustatytą terminą nepateikimas, kai šį pranešimą ir (ar) prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
53 straipsnio redakcija nuo 2023 m. sausio 1 d. iki 2024 gruodžio 31 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Prašymo įregistruoti nustatytas sanitarinės apsaugos, aerodromo triukšmo apsaugines zonas Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
53 straipsnio redakcija nuo 2025 m. sausio 1 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų ir neįregistravus šių zonų Nekilnojamojo turto registre
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Prašymo įregistruoti nustatytas sanitarinės apsaugos, aerodromo triukšmo apsaugines zonas Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.

### 0a63dece04de
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 53

---

## Lietuvos Respublikos muitinės įstatymas
Citing article, long: the part in question whole, the rest shortened:
61 straipsnis. Reikšmingi ir kartotiniai teisės aktų pažeidimai
1. Taikant muitinės įgyvendinamus teisės aktus, reikšmingu teisės aktų pažeidimu laikoma asmens arba juridinio asmens darbuotojo padaryta nusikalstama veika arba administ […]
2. Taikant šio straipsnio 1 dalį, vertinami asmens teisės aktų pažeidimai, padaryti per paskutinius trejus metus iki asmens padarytų teisės aktų pažeidimų vertinimo dieno […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
LAIKINAI EINANTIS
RESPUBLIKOS PREZIDENTO PAREIGAS ARTŪRAS PAULAUSKAS
Lietuvos Respublikos
muitinės įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1987 m. liepos 23 d. Tarybos reglamentas (EEB) Nr. 2658/87 dėl tarifų ir statistinės nomenklatūros bei dėl Bendrojo muitų tarifo (OL 2004 m. specialusis leidimas, 2 sk […]
2. 1988 m. gruodžio 15 d. Komisijos reglamentas (EEB) Nr. 3915/88, išdėstantis nuostatas dėl Tarybos reglamento (EEB) Nr. 918/83, nustatančio Bendrijos atleidimo nuo muit […]
3. 1997 m. kovo 13 d. Tarybos reglamentas (EB) Nr. 515/97 dėl valstybių narių administracinių institucijų tarpusavio pagalbos ir dėl pastarųjų bei Komisijos bendradarbiav […]
4. 2000 m. gegužės 22 d. Tarybos reglamentas (EB, Euratomas), Nr. 1150/2000, įgyvendinantis Sprendimą 94/728/EB, Euratomas dėl Bendrijų nuosavų išteklių sistemos (OL 2004 […]
5. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 638/2004 dėl prekybos prekėmis tarp valstybių narių Bendrijos statistinių duomenų, panaikinantis  […]
6. 2004 m. lapkričio 18 d. Komisijos reglamentas (EB) Nr. 1982/2004, įgyvendinantis Europos Parlamento ir Tarybos reglamentą (EB) Nr. 638/2004 dėl prekybos prekėmis tarp  […]
>>> 7. 2008 m. sausio 15 d. Europos Parlamento ir Tarybos sprendimas Nr. 70/2008/EB dėl nepopierinės muitinės ir verslo aplinkos (OL 2008 L 23, p. 21).
8. 2009 m. gegužės 6 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 471/2009 dėl Bendrijos statistikos, susijusios su išorės prekyba su ES nepriklausančiomis šalim […]
9. 2009 m. lapkričio 16 d. Tarybos reglamentas (EB) Nr. 1186/2009, nustatantis Bendrijos atleidimo nuo muitų sistemą (OL 2009 L 324, p. 23).
10. 2010 m. vasario 2 d. Komisijos reglamentas (ES) Nr. 92/2010, kuriuo įgyvendinamos Europos Parlamento ir Tarybos reglamento (EB) Nr. 471/2009 dėl Bendrijos statistikos […]
11. 2010 m. vasario 9 d. Komisijos reglamentas (ES) Nr. 113/2010, kuriuo įgyvendinamos Europos Parlamento ir Tarybos reglamento (EB) Nr. 471/2009 dėl Bendrijos statistiko […]
12. 2011 m. lapkričio 28 d. Komisijos įgyvendinimo reglamentas (ES) Nr. 1224/2011, išdėstantis Tarybos reglamento (EB) Nr. 1186/2009, nustatančio Bendrijos atleidimo nuo  […]
13. 2011 m. lapkričio 28 d. Komisijos įgyvendinimo reglamentas (ES) Nr. 1225/2011, išdėstantis Tarybos reglamento (EB) Nr. 1186/2009, nustatančio Bendrijos atleidimo nuo  […]
14. 2012 m. sausio 31 d. Komisijos įgyvendinimo reglamentas (ES) Nr. 80/2012, išdėstantis biologinių ir cheminių medžiagų, numatytų Tarybos reglamento (EB) Nr. 1186/2009, […]
15. 2013 m. birželio 12 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 608/2013 dėl muitinės atliekamo intelektinės nuosavybės teisių vykdymo užtikrinimo, kuriuo p […]
16. 2013 m. spalio 9 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 952/2013, kuriuo nustatomas Sąjungos muitinės kodeksas (OL 2013 L 269, p. 1).
17. 2013 m. gruodžio 4 d. Komisijos įgyvendinimo reglamentas (ES) Nr. 1352/2013, kuriuo nustatomos Europos Parlamento ir Tarybos reglamente (ES) Nr. 608/2013 dėl muitinės […]
18. 2015 m. liepos 28 d. Komisijos deleguotasis reglamentas (ES) 2015/2446, kuriuo Europos Parlamento ir Tarybos reglamentas (ES) Nr. 952/2013 papildomas išsamiomis taisy […]
19. 2015 m. lapkričio 24 d. Komisijos įgyvendinimo reglamentas (ES) 2015/2447, kuriuo nustatomos išsamios tam tikrų Europos Parlamento ir Tarybos reglamento (ES) Nr. 952/ […]
20. 2015 m. gruodžio 17 d. Komisijos deleguotasis reglamentas (ES) 2016/341, kuriuo Europos Parlamento ir Tarybos reglamentas (ES) Nr. 952/2013 papildomas tam tikrų Sąjun […]
21. 2016 m. birželio 8 d. Europos Parlamento ir Tarybos reglamentas (ES) 2016/1036 dėl apsaugos nuo importo dempingo kaina iš Europos Sąjungos narėmis nesančių valstybių  […]
22. 2016 m. birželio 8 d. Europos Parlamento ir Tarybos reglamentas (ES) 2016/1037 dėl apsaugos nuo subsidijuoto importo Europos Sąjungos narėmis nesančių valstybių (Kodi […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo 79 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo 80 straipsnio pakeitimo ir priedo pakeitimo ir papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo 11, 13, 16, 30, 31, 39, 79, 107 straipsnių ir priedo pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo 57 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo 9, 16, 21 ir 23 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 IV skyriaus ketvirtojo skirsnio pavadinimo, 80 straipsnio ir priedo pakeitimo, Įstatymo papildymo 40-1 straipsniu ir 81 […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 25 ir 26 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 39 ir 107 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 3, 69 straipsnių ir priedo pakeitimo ir 70, 71, 72, 73, 74, 75, 76, 77 straipsnių pripažinimo netekusiais galios įstaty […]
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 3, 7, 15, 17 straipsnių pakeitimo ir Įstatymo papildymo 18-1 ir 18-2 straipsniais įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 papildymo 56-1 straipsniu įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 24 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 16 straipsnio pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 3, 22 ir 23 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 3 ir 46 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos muitinės įstatymo Nr. IX-2183 10, 30, 35 ir 53 straipsnių pakeitimo įstatymas

### xf2b28a8e254
Tool says: the number of a cited EU act is written the wrong way.
Details: cituojamo akto data ar numeris nesutampa | cited: 2008-01-15, number: 70/2008, number_year: 1970

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
7 straipsnis. Baigiamosios nuostatos
1. Vyriausybė turi teisę pratęsti pagal šio įstatymo 2 straipsnį išduotos paskolos ar jos dalies grąžinimo terminą, bet ne ilgiau kaip 12 mėnesių.
>>> 2. Lietuvos valstybiniam komerciniam bankui iki jo privatizavimo pabaigos netaikomi Komercinių bankų įstatymo [[39 straipsnio 3 dalyje]] nurodyti terminai bei 45 straipsnio nuostatos.
3. Didinant Lietuvos valstybinio komercinio banko akcinį kapitalą, netaikoma Akcinių bendrovių įstatymo 43 straipsnio 4 dalies 1 punkto nuostata.
4. Lietuvos valstybinis komercinis bankas turi įvykdyti visus Lietuvos banko nustatytus veiklos riziką ribojančius normatyvus iki 1998 m. kovo 31 d. Jeigu Lietuvos valstybinis komercinis bankas neįvykdo šio reikalavimo, Vyriausybė per 10 dienų pateikia Seimui svarstyti sprendimo dėl banko tolesnės veiklos projektą.
Įstatymas papildytas straipsniu:
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS

### 92c225a68f31
Tool says: a law that is no longer in force is cited.
Details: „39 straipsnio 3 dalyje“ → Lietuvos Respublikos komercinių bankų įstatymas komercinių bankų įstatymo
Reference: „39 straipsnio 3 dalyje“ at 7 str. 2 d.
Register: the cited law is not in force since 2004-05-01.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
76 straipsnis. Pagal patvirtintą sesijos darbų programą
¶1 Seimo Pirmininkas kartu su kancleriu rengia detalų savaitės
¶2 posėdžių darbotvarkės projektą ir pateikia jį svarstyti Seniūnų
¶3 sueigai. Pasiūlymus teikia valdybos nariai, Seniūnų sueigos
¶4 nariai, komitetai, kiti Seimo nariai ir Vyriausybė. Darbotvarkėje
¶5 turi būti nurodytas posėdžių laikas, svarstomi klausimai,
¶6 projekto registracijos numeris, svarstymo stadija, pranešėjai bei
¶7 papildomi pranešėjai. Kartu Seimui turi būti pranešta apie
¶8 nepriimtus pasiūlymus. Jeigu savaitės posėdžių metu nespėjama
¶9 išnagrinėti kurio nors klausimo, jis įrašomas į kitos savaitės
¶10 pirmojo posėdžio darbotvarkę.
¶11 Į savaitės darbotvarkę įrašomi tik sesijos darbų programoje
¶12 esantys klausimai, kuriems pagal šio statuto 21 skirsnyje
¶13 numatytus reikalavimus yra tinkamai parengti įstatymų, nutarimų
¶14 ar kitų aktų projektai, išskyrus šio statuto numatytus atvejus.
¶15 Seniūnų sueiga savo posėdyje sprendžia, ar pritarti
>>> ¶16 kiekvienam pateiktos darbotvarkės punktui šio statuto 24
¶17 straipsnio ketvirtojoje dalyje nustatyta tvarka. Jei kurie nors
¶18 punktai priimami tik balsų dauguma, Seimui jie pateikiami kaip
¶19 rekomendaciniai.
¶20 Jeigu numatoma dirbti vieną dieną per savaitę, Seniūnų
¶21 sueiga gali teikti iš karto kitos posėdžių dienos darbotvarkę.
¶22 Tokiu atveju jos parengimui, priėmimui ir keitimui taikomi tie
¶23 patys reikalavimai kaip ir savaitės posėdžių darbotvarkei.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „24 straipsnis“ in the law today.
Straipsnio „24 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 59).

### c50a5997a25d
Tool says: the cited place does not exist in the same law.
Details: „24
straipsnio ketvirtojoje dalyje“ → Lietuvos Respublikos Seimo statutas 24
Reference: „24
straipsnio ketvirtojoje dalyje“ at 76 str. 3 d.

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
420 straipsnis. Pavojingas ir chuliganiškas vairavimas, Kelių eismo taisyklėse nustatyto draudimo lenkti ar įvažiuoti į priešpriešinio eismo juostą pažeidimas
1. Transporto priemonių vairavimas vienu metu ar paeiliui padarant kelis grėsmę eismo saugumui keliančius eismo taisyklių pažeidimus, lenkimas vietose, kuriose pagal Kelių eismo taisykles draudžiama lenkti, vairavimas neteisėtai organizuotose transporto priemonių lenktynėse, pavojingą situaciją sukėlęs (t. y. privertęs kitus eismo dalyvius staigiai keisti judėjimo greitį, kryptį arba imtis kitokių veiksmų savo ar kitų žmonių saugumui užtikrinti) Kelių eismo taisyklių pažeidimas, tokią pat pavojingą situaciją sukėlęs įvažiavimas į priešpriešinio eismo juostą pažeidžiant Kelių eismo taisyklių reikalavimus
užtraukia baudą vairuotojams nuo vieno šimto septyniasdešimt iki dviejų šimtų trisdešimt eurų ir neturintiems teisės vairuoti transporto priemones asmenims – nuo keturių šimtų penkiasdešimt iki šešių šimtų eurų.
2. Chuliganiškas vairavimas, t. y. pavojų eismo saugumui arba savo ar kitų žmonių saugumui keliantis Kelių eismo taisyklių pažeidimas dėl chuliganiškų paskatų,
užtraukia baudą vairuotojams nuo keturių šimtų penkiasdešimt iki penkių šimtų penkiasdešimt eurų ir neturintiems teisės vairuoti transporto priemones asmenims – nuo septynių šimtų penkiasdešimt iki vieno tūkstančio eurų.
3. Šio straipsnio 2 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą vairuotojams nuo penkių šimtų penkiasdešimt iki aštuonių šimtų eurų ir neturintiems teisės vairuoti transporto priemones asmenims – nuo vieno tūkstančio iki vieno tūkstančio dviejų šimtų eurų.
4. Šio straipsnio 1 dalyje nurodyti veiksmai, padaryti neblaivaus (ne mažiau negu 0,41 promilės, bet ne daugiau negu 1,5 promilės) arba apsvaigusio nuo narkotinių, psichotropinių ar kitų psichiką veikiančių medžiagų asmens, taip pat vengusio apsvaigimo patikrinimo arba alkoholį (nustatytas ne mažiau negu 0,41 promilės neblaivumas), narkotines, psichotropines ar kitas psichiką veikiančias medžiagas vartojusio iki patikrinimo asmens,
užtraukia baudą vairuotojams nuo devynių šimtų iki vieno tūkstančio dviejų šimtų eurų.
5. Šio straipsnio 2 dalyje numatyti veiksmai, padaryti neblaivaus (ne mažiau negu 0,41 promilės, bet ne daugiau negu 1,5 promilės) arba apsvaigusio nuo narkotinių, psichotropinių ar kitų psichiką veikiančių medžiagų asmens, taip pat vengusio apsvaigimo patikrinimo arba alkoholį (nustatytas ne mažiau negu 0,41 promilės neblaivumas), narkotines, psichotropines ar kitas psichiką veikiančias medžiagas vartojusio iki patikrinimo asmens,
užtraukia baudą vairuotojams nuo vieno tūkstančio dviejų šimtų iki vieno tūkstančio penkių šimtų eurų.
>>> 6. Už šio straipsnio 1 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo trijų iki šešių mėnesių. Už šio straipsnio 2 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo vienų iki dvejų metų. Už šio straipsnio [[3 dalyje]] numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo vienų metų šešių mėnesių iki dvejų metų šešių mėnesių. Už šio straipsnio 4 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo dvejų iki trejų metų arba asmenims, kuriems nustatytas neblaivumas (ne mažiau negu 0,41 promilės, bet ne daugiau negu 1,5 promilės), teisės vairuoti transporto priemones atėmimą nuo vienų iki dvejų metų ir draudimą vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, nuo vienų metų šešių mėnesių iki dvejų metų. Už šio straipsnio 5 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo trejų iki penkerių metų arba asmenims, kuriems nustatytas neblaivumas (ne mažiau negu 0,41 promilės, bet ne daugiau negu 1,5 promilės), teisės vairuoti transporto priemones atėmimą nuo dvejų iki ketverių metų ir draudimą vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, nuo vienų metų šešių mėnesių iki dvejų metų.
7. Už šio straipsnio 3, 4, 5 dalyse numatytus administracinius nusižengimus gali būti skiriamas transporto priemonės konfiskavimas.

Cited place: in the same article, shown above.

OLDER EDITION (2022-09-01) of the cited article:
420 straipsnis. Pavojingas ir chuliganiškas vairavimas, Kelių eismo taisyklėse nustatyto draudimo lenkti ar įvažiuoti į priešpriešinio eismo juostą pažeidimas
1. Transporto priemonių vairavimas vienu metu ar paeiliui padarant kelis grėsmę eismo saugumui keliančius eismo taisyklių pažeidimus, lenkimas vietose, kuriose pagal Keli […]
užtraukia baudą vairuotojams nuo vieno šimto septyniasdešimt iki dviejų šimtų trisdešimt eurų ir neturintiems teisės vairuoti transporto priemones asmenims – nuo keturių  […]
2. Chuliganiškas vairavimas, t. y. pavojų eismo saugumui arba savo ar kitų žmonių saugumui keliantis Kelių eismo taisyklių pažeidimas dėl chuliganiškų paskatų,
užtraukia baudą vairuotojams nuo keturių šimtų penkiasdešimt iki penkių šimtų penkiasdešimt eurų ir neturintiems teisės vairuoti transporto priemones asmenims – nuo septy […]
3. Šio straipsnio 1 dalyje nurodyti veiksmai, padaryti neblaivaus (daugiau negu 0,4 promilės, bet ne daugiau negu 1,5 promilės) arba apsvaigusio nuo narkotinių, psichotropinių ar kitų psichiką veikiančių medžiagų asmens, taip pat vengusio apsvaigimo patikrinimo arba alkoholį (nustatytas daugiau negu 0,4 promilės neblaivumas), narkotines, psichotropines ar kitas psichiką veikiančias medžiagas vartojusio iki patikrinimo asmens,
užtraukia baudą vairuotojams nuo devynių šimtų iki vieno tūkstančio dviejų šimtų eurų.
4. Šio straipsnio 2 dalyje numatyti veiksmai, padaryti neblaivaus (daugiau negu 0,4 promilės, bet ne daugiau negu 1,5 promilės) arba apsvaigusio nuo narkotinių, psichotro […]
užtraukia baudą vairuotojams nuo vieno tūkstančio dviejų šimtų iki vieno tūkstančio penkių šimtų eurų.
5. Už šio straipsnio 1 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo trijų iki šešių mėnesių. Už šio straip […]

OLDER EDITION (2022-09-01) of the citing provision (420 str. 6 d.):
5. Už šio straipsnio 1 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo trijų iki šešių mėnesių. Už šio straipsnio 2 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo vienų iki dvejų metų. Už šio straipsnio 3 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo dvejų iki trejų metų arba asmenims, kuriems nustatytas lengvas neblaivumas (daugiau negu 0,4 promilės, bet ne daugiau negu 1,5 promilės), teisės vairuoti transporto priemones atėmimą nuo vienų iki dvejų metų ir draudimą vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, nuo vienų metų šešių mėnesių iki dvejų metų. Už šio straipsnio 4 dalyje numatytą administracinį nusižengimą privaloma skirti teisės vairuoti transporto priemones atėmimą nuo trejų iki penkerių metų arba asmenims, kuriems nustatytas lengvas neblaivumas (daugiau negu 0,4 promilės, bet ne daugiau negu 1,5 promilės), teisės vairuoti transporto priemones atėmimą nuo dvejų iki ketverių metų ir draudimą vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, nuo vienų metų šešių mėnesių iki dvejų metų.

### a751ea687536
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 420 str. 3 d., bet tekstas, kuris ten buvo 2022-09-01 redakcijoje, dabar yra 420 str. 4 d.
Reference: „3 dalyje“ at 420 str. 6 d.

---

## Lietuvos Respublikos specialios paskirties akcinės bendrovės "Lietuvos energija" reorganizavimo įstatymas
Citing article, whole:
3 straipsnis. Reorganizavimo tvarka
1. Seimui pritarus Vyriausybės pateiktam įstatinio kapitalo ir prievolių (įsipareigojimų) paskirstymui tarp naujai steigiamų akcinių bendrovių, numatytam reorganizavimo projekte, ir Vyriausybei pritarus visam pateiktam reorganizavimo projektui, specialios paskirties akcinės bendrovės „Lietuvos energija“ visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų dauguma gali priimti nutarimą reorganizuoti bendrovę ir patvirtinti reorganizavimo projektą bei parengtus reorganizavimo metu steigiamų bendrovių įstatus.
2. Specialios paskirties akcinės bendrovės „Lietuvos energija“ nepagrindinės veiklos filialų ir padalinių (Kruonio HAE statybos valdyba, Šiaulių energetikos statyba, Elektros tinklų statyba, Gelžbetoninių atramų gamykla, viešbutis „Elektra“) turto pagrindu įkurtų bendrovių akcijos ne vėliau kaip iki 2002 m. gruodžio 31 d. turi būti perduotos po reorganizavimo įsikūrusių akcinių bendrovių akcininkams proporcingai jiems priklausančių šių bendrovių akcijų skaičiui, atitinkamai sumažinant akcinės bendrovės „Lietuvos energija“ įstatinį kapitalą ir valstybei priklausančias akcijas perduodant valstybės įmonei Valstybės turto fondui. Apie akcinės bendrovės „Lietuvos energija“ įstatinio kapitalo mažinimą viešai skelbiama du kartus ne mažesniu kaip 14 dienų intervalu. Dėl įstatinio kapitalo sumažinimo akcinės bendrovės „Lietuvos energija“ įstatų pakeitimai įmonių rejestre registruojami ne anksčiau kaip po 14 dienų po to, kai antrą kartą buvo viešai paskelbta apie įstatinio kapitalo mažinimą ir buvo suteiktos garantijos jų pareikalavusiems kreditoriams.
3. Reorganizavimo metu specialios paskirties akcinės bendrovės „Lietuvos energija“ turtas vertinamas ir apskaičiuojamas pagal likutinę balansinę vertę, vadovaujantis Buhalterinės apskaitos pagrindų įstatymu bei kitais teisės aktais.
4. Po specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo specialios paskirties akcinės bendrovės „Lietuvos energija“ akcininkų akcijos skirstomos proporcingai po reorganizavimo veiklą tęsiančios akcinės bendrovės „Lietuvos energija“ ir reorganizuojant steigiamų bendrovių įstatiniams kapitalams.
5. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti įmonių rejestro tvarkytojui ne vėliau kaip per 5 darbo dienas nuo reorganizavimo projektą patvirtinusio susirinkimo dienos.
6. Apie specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimą viešai skelbiama du kartus ne mažesniu kaip 14 dienų intervalu.
7. Visos reorganizuojamos specialios paskirties akcinės bendrovės „Lietuvos energija“ teisės ir prievolės (įsipareigojimai) perduodami po reorganizavimo veiksiančioms bendrovėms. Reorganizuojama specialios paskirties akcinė bendrovė „Lietuvos energija“ privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam kreditoriui. Klausimą dėl reikalavimo teisės Baltarusijos valstybiniam energetikos koncernui „Belenergo“ už pateiktą elektros energiją perdavimo sprendžia Lietuvos Respublikos Vyriausybė.
8. Specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo metu steigiamos bendrovės ir jų įstatai registruojami po steigiamųjų akcininkų susirinkimų, vadovaujantis Juridinių asmenų registro įstatymu. Reorganizavimo metu steigiamos bendrovės vietoj steigimo sutarties pateikia specialios paskirties akcinės bendrovės „Lietuvos energija“ visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolą.
9. Valstybės garantijos bankams dėl suteiktų paskolų specialios paskirties akcinei bendrovei „Lietuvos energija“ galioja ir po reorganizavimo veiksiančioms bendrovėms, perėmusioms prievoles pagal šias paskolas.
10. Specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo projekte, suderinus su Finansų ministerija, turi būti nustatytas specialios paskirties akcinės bendrovės „Lietuvos energija“ prievolių pagal valstybės vardu ar su valstybės garantija gautas paskolas perėmimas.
11. Po specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo veiklą tęsiančios akcinės bendrovės „Lietuvos energija“ ir reorganizavimo metu naujai įsteigtų bendrovių tarpusavio santykiai elektros energijos gamybos, perdavimo, paskirstymo ir kitose srityse, iki įsigalios Elektros energetikos įstatymas ir bus parengti su jo įgyvendinimu susiję teisės aktai, turi būti nustatyti specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo projekte.
12. Reorganizuotos akcinės bendrovės „Lietuvos energija“ ir akcinės bendrovės Mažeikių elektrinės tarpusavio santykiai naudojant 110 kV įtampos uždarą skirstyklą turi būti nustatyti dvišale sutartimi, numatant laisvą ir neapmokestinamą akcinės bendrovės Mažeikių elektrinės generatorių pagamintos elektros energijos perdavimą per šią skirstyklą į uždarą šios elektrinės 6 kV įtampos skirstyklą.
>>> 13. Reorganizuojamos specialios paskirties akcinės bendrovės „Lietuvos energija“ mokestiniai nuostoliai, susidarę reorganizuojamai specialios paskirties akcinei bendrovei „Lietuvos energija“ iš bendrųjų pajamų atskaičius investicijai skirtas lėšas Juridinių asmenų pelno mokesčio įstatymo [[21 straipsnio 1 dalies 2 punkte]] nustatytu apskaičiavimo būdu, proporcingai perkeliami atsižvelgiant į po reorganizavimo veiklą tęsiančios akcinės bendrovės „Lietuvos energija“ liekančio ir reorganizuojant steigiamoms bendrovėms perduodamo ilgalaikio materialiojo turto įsigijimo vertės dalį, kuriai buvo pritaikytas Juridinių asmenų pelno mokesčio įstatymo 21 straipsnio 1 dalies 2 punkte nustatytas investicijai skirtų lėšų apskaičiavimo būdas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_______________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
SPECIALIOS PASKIRTIES AKCINĖS BENDROVĖS „LIETUVOS ENERGIJA“ REORGANIZAVIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Redagavo: Aušra Petraitienė (2001-07-18)
[email protected]

### 7ca4c307e57f
Tool says: a law that is no longer in force is cited.
Details: „21 straipsnio 1 dalies 2 punkte“ → Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas juridinių asmenų pelno mokesčio įstatymo
Reference: „21 straipsnio 1 dalies 2 punkte“ at 3 str. 13 d.
Register: the cited law is not in force since 2003-01-01.

### 7c27a3d7619f
Tool says: a law that is no longer in force is cited.
Details: „21 straipsnio 1 dalies 2 punkte“ → Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas juridinių asmenų pelno mokesčio įstatymo
Reference: „21 straipsnio 1 dalies 2 punkte“ at 3 str. 13 d.
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos valstybės paramos ginkluoto pasipriešinimo (rezistencijos) dalyviams įstatymas
Citing article, whole:
3 straipsnis. Kario savanorio laidojimo išlaidų kompensacija
>>> 1. Kariai savanoriai laidojami Lietuvos Respublikos valstybės biudžeto lėšomis, juos laidojančiam asmeniui, kaip ši sąvoka apibrėžiama Lietuvos Respublikos paramos mirties atveju įstatyme, skiriant 20 bazinių socialinių išmokų dydžio kario savanorio laidojimo išlaidų kompensaciją.
2. Kario savanorio laidojimo išlaidų kompensacijos dydis apskaičiuojamas pagal kario savanorio mirties mėnesį galiojusį bazinės socialinės išmokos dydį.

### 3ca3ccbd77c3
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „biudžeto lėšomis juos laidojančiam asmeniui“ apibrėžiama pagal  paramos mirties atveju įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
161 straipsnis. Viešieji juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas arba įmonių restruktūrizavimo administravimo paslaugas
>>> 1. Viešieji juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (arba) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. neturi teisės būti paskirti nemokumo administratoriais.
>>> 2. Lietuvos Respublikoje įsteigti viešieji juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (arba) įmonių restruktūrizavimo administravimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. tęsia juridinių asmenų nemokumo procesų, kurių administratoriais jie yra paskirti iki 2019 m. gruodžio 31 d., administravimą iki teismo nutarties nutraukti juridinio asmens nemokumo bylą arba teismo sprendimo dėl juridinio asmens pabaigos ar juridinio asmens restruktūrizavimo pabaigos įsiteisėjimo dienos.

### ba3472933b7e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.

### 63119dfc5a60
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.

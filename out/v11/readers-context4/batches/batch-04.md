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

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
102 straipsnis. Priežiūros institucijos teisės nagrinėjant finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimus
1. Priežiūros institucija organizuoja ir atlieka patikrinimus, kad nustatytų, ar laikomasi šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūro […]
2. Reikalavimai priežiūros institucijos rengiamiems patikrinimams nustatyti Lietuvos banko įstatymo 42^1 straipsnyje. Atlikdami patikrinimą, priežiūros institucijos tarna […]
3. Priežiūros institucija Lietuvos banko įstatymo nustatyta tvarka finansų maklerio įmonei, finansų patarėjo įmonei, trečiosios valstybės įmonės filialui, rinkos operator […]
1) laikinai sustabdyti arba nutraukti prekybą reguliuojamoje rinkoje ar kitoje prekybos vietoje arba finansinių priemonių įtraukimą į prekybą reguliuojamoje rinkoje ar ki […]
2) per jos nustatytą terminą pašalinti finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimus ar veiklos trūkumus;
3) sustabdyti arba nutraukti konkrečios finansinės priemonės platinimą ar prekybą ja;
4) nutraukti ar sustabdyti profesinės veiklos, susijusios su investicinėmis ir (ar) papildomomis paslaugomis, teikimą;
5) atkurti iki finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimo buvusią padėtį;
6) finansų maklerio įmonei turėti nuosavų lėšų, kurios viršytų šiame įstatyme ir Reglamente (ES) 2019/2033 nustatytus nuosavų lėšų reikalavimus;
7) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
8) parengti ir įgyvendinti per jos nustatytą terminą jai priimtiną nustatytų pažeidimų ir (ar) trūkumų pašalinimo priemonių planą;
9) suformuoti papildomus specialiuosius atidėjinius arba tinkamai įvertinti turtą pagal kapitalo reikalavimus;
10) nevykdyti tam tikros veiklos, nesudaryti tam tikrų sandorių, sumažinti tokios veiklos arba sandorių apimtis arba sumažinti investicijas į veiklą, kuri kelia pernelyg  […]
11) sumažinti su finansų maklerio įmonės veikla, produktais ir sistemomis, įskaitant tretiesiems asmenims perduotą veiklą, susijusias rizikas;
12) sumažinti kintamąją atlygio dalį kaip procentinę grynųjų pajamų dalį, mokamą finansų maklerio įmonės vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kap […]
13) naudoti finansų maklerio įmonės grynąjį pelną nuosavoms lėšoms didinti;
14) apriboti arba nutraukti pelno paskirstymą finansų maklerio įmonės akcininkams arba palūkanų mokėjimą finansų maklerio įmonės išleistų ne nuosavybės vertybinių popieri […]
15) jai pateikti papildomą informaciją, reikalingą priežiūros funkcijoms atlikti, arba ją teikti dažniau;
16) vykdyti papildomus likvidumo reikalavimus;
17) viešai atskleisti papildomą informaciją;
18) vykdyti papildomus reikalavimus dėl veiklos rizikos ribojimo;
19) įpareigoti sumažinti tam tikrą poziciją arba riziką;
20) įpareigoti finansų maklerio įmonę ar rinkos operatorių pakeisti vadovą;
21) kai nustatoma, kad dėl pažeidimo buvo gautas pelnas ar išvengta nuostolių, nurodyti atlyginti nukentėjusiesiems padarytą žalą;
22) nutraukti Reglamente (ES) Nr. 1286/2014 nustatytų reikalavimų neatitinkančio pagrindinės informacijos investuotojams dokumento viešą skelbimą bei teikimą investuotoja […]
22^1) finansų maklerio įmonei naudoti didesnius multiplikatoriaus koeficientus, kaip tai nurodyta Reglamente (ES) 2019/2033;
22^2) sustiprinti tvarką, procesus, mechanizmus ir strategijas, įdiegtus pagal šio įstatymo 14^1 ir 16 straipsnius;
22^3) per vienus metus pateikti priežiūros reikalavimų pagal šį įstatymą ir Reglamentą (ES) 2019/2033 vykdymo planą, nustatyti galutinį to plano įgyvendinimo terminą ir p […]
22^4) sumažinti finansų maklerio įmonės tinklo ir informacinių sistemų saugumui kylančią riziką, kad būtų užtikrintas jų procesų, duomenų ir turto slaptumas, vientisumas  […]
22^5) sustabdyti finansų maklerio įmonių vykdomą bet kokių emitentų remiamų tyrimų, kurie buvo rengiami nesilaikant emitentų remiamiems tyrimams taikomo ES elgesio kodeks […]
22^6) sumažinti pozicijas pagrindinės sandorio šalies atžvilgiu arba jas perskirstyti savo tarpuskaitos sąskaitose pagal Reglamento (ES) Nr. 648/2012 7a straipsnį, jeigu  […]
23) pateikti priežiūros institucijai reikalavimų laikymosi atkūrimo planą, parengtą pagal šio įstatymo ir Reglamento (ES) Nr. 575/2013 reikalavimus, ir nustatyti galutinį […]
24) atlikti kitus veiksmus arba neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidimai ar veiklos trūkumai.
4. Šio straipsnio 3 dalyje nustatyti privalomi nurodymai gali būti duodami, kai yra bent vienas iš šių pagrindų:
1) priežiūros institucija nustato arba turi pagrindą įtarti teisės aktų, kurių laikymosi priežiūra priskirta jos kompetencijai, pažeidimus arba finansų maklerio įmonės, f […]
2) priežiūros institucija turi duomenų, kad per ateinančius 12 mėnesių teisės aktai, kurių laikymosi priežiūra priskirta jos kompetencijai, gali būti pažeisti;
3) kyla grėsmė finansų maklerio įmonės, finansų patarėjo įmonės, trečiosios valstybės įmonės filialo, rinkos operatoriaus, informacijos apie sandorius paslaugų teikėjo ar […]
5. Pagal šio straipsnio 3 dalies 6 ir 16 punktus nustatant tinkamą individualaus nuosavų lėšų reikalavimo dydį, taip pat papildomus likvidumo reikalavimus, atsižvelgiama  […]
6. Šio straipsnio 4 dalies 1 ir 3 punktuose nurodytais atvejais priežiūros institucija, mutatis mutandis vadovaudamasi Lietuvos banko įstatymo 42^1 straipsnyje teismo lei […]
>>> 7. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas, pažeidžia šio įstatymo, Reglamento (ES) Nr. 575/2013, Reglamento (ES) Nr. 600/2014 3, 4, 5, 6, 7, 14, 15, 16, 17, 24, 25 ir 26 straipsniuose nustatytus reikalavimus, arba turėdama duomenų, kad artimiausiu metu dėl sparčiai blogėjančios finansinės būklės finansų maklerio įmonė juos pažeis, turi teisę finansų maklerio įmonei duoti šiuos privalomus nurodymus:
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba gaivinimo planą atnaujinti, kai šioje dalyje nustatytų nurodymų taikymą paskatinusios aplinkybės skiriasi nuo galiojančiame gaivinimo plane nustatytų prielaidų, ir įgyvendinti vieną ar daugiau atnaujintame gaivinimo plane nustatytų procedūrų ar priemonių per priežiūros institucijos nustatytą laikotarpį, užtikrinant, kad būtų pašalintos šioje dalyje nustatytų priemonių taikymą paskatinusios aplinkybės;
2) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną finansų maklerio įmonės veiklos pakeitimo priemonių planą;
3) sušaukti finansų maklerio įmonės visuotinį akcininkų susirinkimą ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu finansų maklerio įmonės organai nevykdo reikalavimo sušaukti visuotinį akcininkų susirinkimą, priežiūros institucija turi teisę pati sušaukti visuotinį akcininkų susirinkimą, parengti jo darbotvarkę ir reikalauti, kad jame būtų apsvarstyti jos pasiūlyti klausimai;
4) nušalinti arba pakeisti vieną ar daugiau finansų maklerio įmonės vadovų ar asmenų, priklausančių finansų maklerio įmonės vyresniajai vadovybei, jeigu priežiūros institucija nustato, kad tas asmuo (asmenys) neatitinka šio įstatymo 9 straipsnyje nustatytų reikalavimų;
5) parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą, vadovaujantis gaivinimo planu;
6) pakeisti finansų maklerio įmonės verslo strategiją;
7) pakeisti finansų maklerio įmonės teisinę ir organizacinę ar veiklos struktūrą.
>>> 8. Kai šio straipsnio 7 dalyje nustatyti privalomi nurodymai duodami finansų maklerio įmonei, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas ir kuri priklauso finansinei grupei, šiai įmonei mutatis mutandis taikomos Lietuvos Respublikos bankų įstatymo 75^2 straipsnio nuostatos.
9. Finansų maklerio įmonė, finansų patarėjo įmonė, trečiosios valstybės įmonės filialas, rinkos operatorius, centrinis depozitoriumas, įgaliotas konsultantas, gyvybės dra […]
>>> 10. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas, atitinka šio straipsnio 7 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertvarkymo institucijai (toliau – pertvarkymo institucija). Tokiu atveju (įskaitant atvejus, kai priežiūros institucija atlieka patikrinimus pagal šį straipsnį) priežiūros institucija turi teisę gauti visą informaciją, būtiną pertvarkymo planui, parengtam pagal Finansinio tvarumo įstatymą, atnaujinti, galimam finansų maklerio įmonės pertvarkymui pasirengti ir jos turtui bei įsipareigojimams įvertinti. Priežiūros institucija šią informaciją turi pateikti pertvarkymo institucijai.
10^1. Taikydama šio straipsnio 3 dalies 15 punktą, priežiūros institucija gali nustatyti reikalavimus finansų maklerio įmonėms teikti papildomą informaciją arba ją teikti […]
1) taikomas vienas iš šio straipsnio 4 dalies 1 ir 2 punktuose nurodytų pagrindų;
2) priežiūros institucijos vertinimu, būtina rinkti duomenis, kuriais būtų galima įrodyti, kad yra šio straipsnio 4 dalies 2 punkte nurodytas pagrindas;
3) papildomos informacijos reikalaujama atliekant šio įstatymo 152 straipsnyje nurodytą priežiūrinį tikrinimą ir vertinimą.
10^2. Šio straipsnio 10^1 dalies tikslais informacija laikoma dubliuojama, kai priežiūros institucija jau turi tokią pat arba iš esmės tokią pat informaciją ar kai prieži […]
11. Jeigu pagal šį įstatymą pritaikomos finansų maklerio įmonės veiklą ribojančios priemonės ar iškeliama finansų maklerio įmonės likvidavimo byla, kaip jie suprantami pa […]
12. Priežiūros institucija gali prašyti, kad valstybių narių priežiūros institucijos atliktų reikalingus patikrinimus šių valstybių teritorijoje ir kad tokiuose patikrini […]
13. Priežiūros institucija gali kreiptis į Europos vertybinių popierių ir rinkų instituciją, kai kitos valstybės narės priežiūros institucija:
1) laiku neatsako į prašymą dėl informacijos pateikimo arba atsisako pateikti informaciją;
2) laiku neatsako į prašymą bendradarbiauti vykdant priežiūrą, atliekant patikrinimą, kaip nustatyta šio įstatymo 96 straipsnyje, arba šį prašymą atmeta;
3) laiku neatsako į prašymą leisti priežiūros institucijos tarnautojams dalyvauti atliekant patikrinimą šios valstybės narės teritorijoje arba jį atmeta.
14. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 7 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.
15. Priežiūros institucija pertvarkymo instituciją informuoja apie papildomo kapitalo reikalavimo dydžius, nustatytus pagal šio straipsnio 3 dalies 6 punktą.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2018-06-15) of the cited article:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinį kapitalą sudaro vieno ar daugiau Reglamento (ES) Nr. 575/2013 26 straipsnio 1 dalies a–e punktuose nustatytų nuosavo kapitalo dalių suma.
2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.
3. Finansų maklerio įmonių, kurios neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, bet saugo klientų pinigus arba finansines priemones ir teikia vieną arba kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, pradinis kapitalas turi būti ne mažesnis kaip 125 tūkstančiai eurų.
4. Finansų maklerio įmonių, kurios gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, tačiau neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, taip pat neturi teisės saugoti klientų pinigų ar finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 50 tūkstančių eurų.
5. Pagal šio straipsnio 3 ir 4 dalis nustatant pradinio kapitalo dydį, finansinių priemonių pozicijų turėjimas, siekiant investuoti nuosavas lėšas, nelaikomas šio įstatymo 3 straipsnio 26 dalies 3 punkte nurodyta investicine paslauga.
6. Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodytos finansų maklerio įmonės turi tenkinti vieną iš šių reikalavimų:
1) turėti 50 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jų veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 1 milijoną eurų vienam draudžiamajam įvykiui ir 1,5 milijono eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
7. Jeigu Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodyta įmonė taip pat vykdo draudimo ir perdraudimo tarpininkavimo veiklą Draudimo įstatymo nustatyta tvarka, ji, be šiai veiklai Draudimo įstatyme nustatytų reikalavimų, papildomai turi tenkinti vieną iš šių reikalavimų:
1) turėti 25 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jos veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 500 tūkstančių eurų vienam draudžiamajam įvykiui ir 750 tūkstančių eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
8. Vietos įmonės turi turėti 50 tūkstančių eurų pradinį kapitalą, jeigu jos teikia investicines paslaugas kitose Europos Sąjungos valstybėse narėse per įsteigtą filialą arba jo neįsteigusios.

OLDER EDITION (2018-06-15) of the citing provision (102 str. 10 d.):
10. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, atitinka šio straipsnio 7 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertvarkymo institucijai (toliau – pertvarkymo institucija). Tokiu atveju (įskaitant atvejus, kai priežiūros institucija atlieka patikrinimus pagal šį straipsnį) priežiūros institucija turi teisę gauti visą informaciją, būtiną pertvarkymo planui, parengtam pagal Finansinio tvarumo įstatymą, atnaujinti, galimam finansų maklerio įmonės pertvarkymui pasirengti ir jos turtui bei įsipareigojimams įvertinti. Priežiūros institucija šią informaciją turi pateikti pertvarkymo institucijai.

OLDER EDITION (2018-06-15) of the citing provision (102 str. 7 d.):
7. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, pažeidžia šio įstatymo, Reglamento (ES) Nr. 575/2013, Reglamento (ES) Nr. 600/2014 3, 4, 5, 6, 7, 14, 15, 16, 17, 24, 25 ir 26 straipsniuose nustatytus reikalavimus, arba turėdama duomenų, kad artimiausiu metu dėl sparčiai blogėjančios finansinės būklės finansų maklerio įmonė juos pažeis, turi teisę finansų maklerio įmonei duoti šiuos privalomus nurodymus:
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba gaivinimo planą atnaujinti, kai šioje dalyje nustatytų nurodymų taikymą paskatinusios aplinkybės skiriasi nuo galiojančiame gaivinimo plane nustatytų prielaidų, ir įgyvendinti vieną ar daugiau atnaujintame gaivinimo plane nustatytų procedūrų ar priemonių per priežiūros institucijos nustatytą laikotarpį, užtikrinant, kad būtų pašalintos šioje dalyje nustatytų priemonių taikymą paskatinusios aplinkybės;
2) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną finansų maklerio įmonės veiklos pakeitimo priemonių planą;
3) sušaukti finansų maklerio įmonės visuotinį akcininkų susirinkimą ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu finansų maklerio įmonės organai nevykdo reikalavimo sušaukti visuotinį akcininkų susirinkimą, priežiūros institucija turi teisę pati sušaukti visuotinį akcininkų susirinkimą, parengti jo darbotvarkę ir reikalauti, kad jame būtų apsvarstyti jos pasiūlyti klausimai;
4) nušalinti arba pakeisti vieną ar daugiau finansų maklerio įmonės vadovų ar asmenų, priklausančių finansų maklerio įmonės vyresniajai vadovybei, jeigu priežiūros institucija nustato, kad tas asmuo (asmenys) neatitinka šio įstatymo 9 straipsnyje nustatytų reikalavimų;
5) parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą, vadovaujantis gaivinimo planu;
6) pakeisti finansų maklerio įmonės verslo strategiją;
7) pakeisti finansų maklerio įmonės teisinę ir organizacinę ar veiklos struktūrą.

OLDER EDITION (2018-06-15) of the citing provision (102 str. 8 d.):
8. Kai šio straipsnio 7 dalyje nustatyti privalomi nurodymai duodami finansų maklerio įmonei, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas ir kuri priklauso finansinei grupei, šiai įmonei mutatis mutandis taikomos Lietuvos Respublikos bankų įstatymo 75^2 straipsnio nuostatos.

### 0a205a566ca3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 102 str. 10 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

### 619804e1ae99
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 102 str. 7 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

### 9406428e4df0
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 102 str. 8 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

---

## Lietuvos Respublikos vienišo asmens išmokos įstatymas
Citing article, whole:
2 straipsnis. Sąlygos skirti ir mokėti vienišo asmens išmoką
>>> 1. Vienišo asmens išmoką Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos (toliau – Fondo valdyba) direktoriaus įgaliota (įgaliotos) Valstybinio socialinio draudimo fondo administravimo įstaiga (įstaigos) (toliau – Valstybinio socialinio draudimo fondo administravimo įstaiga) privalo skirti ir mokėti pilnamečiams asmenims ir emancipuotiems nepilnamečiams asmenims, kuriems nustatytas 55 procentų ir mažesnis darbingumo lygis (iki 2005 m. liepos 1 d. pripažinti I, II ar III grupės invalidais), neįgalumo lygis arba kurie yra sukakę senatvės pensijos amžių ir kurie:
1) Lietuvos Respublikos gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka yra deklaravę gyvenamąją vietą Lietuvos Respublikoje arba yra įtraukti į gyvenamosios vietos nedeklaravusių asmenų apskaitą ir yra
2) asmenys, Lietuvos Respublikoje ar užsienio valstybėje nesudarę santuokos, arba
3) asmenys, kurių Lietuvos Respublikoje ar užsienio valstybėje sudarytos santuokos yra pasibaigusios, arba
4) našliai (našlės):
a) kurie (kurios) neturi teisės gauti socialinio draudimo našlių pensijos, valstybinės našlių pensijos, valstybinės našlių rentos ir negauna iš užsienio valstybės periodinės pensinio pobūdžio išmokos našlystės (maitintojo netekimo) atveju arba
b) kuriems (kurioms) paskirtos (paskirtų) socialinio draudimo našlių pensijos, valstybinės našlių pensijos, valstybinės našlių rentos ir (ar) iš užsienio valstybės gaunamos periodinės pensinio pobūdžio išmokos našlystės (maitintojo netekimo) atveju mokėjimas yra sustabdytas ir kuriems (kurioms) atitinkamą kalendorinį mėnesį mokėtinos šiame papunktyje nurodytos išmokos dydis arba bendra šiame papunktyje nurodytų išmokų suma, kai našlys (našlė) turi teisę gauti daugiau negu vieną iš šiame punkte nurodytų išmokų, yra mažesnis (mažesnė) už šio įstatymo 3 straipsnyje nustatytą vienišo asmens išmokos dydį, arba
c) kurie (kurios) turi teisę gauti socialinio draudimo našlių pensiją, valstybinę našlių pensiją, socialinio draudimo našlaičių, šalpos našlaičių ir (ar) valstybinę našlaičių pensiją, tačiau yra pasirinkę gauti socialinio draudimo našlaičių, šalpos našlaičių ir (ar) valstybinę našlaičių pensiją.
2. Mirus vienišo asmens išmokos gavėjui, jį laidojusiam asmeniui, kuris pirmas kreipėsi į šio įstatymo 5 straipsnio 3 dalyje nurodytą įstaigą, išmokama mirusiam asmeniui paskirta vienišo asmens išmoka už jo mirties mėnesį, jeigu ji jam dar nebuvo išmokėta, ir dar viena viso vienišo asmens išmokos dydžio, galiojusio mirusio asmens mirties mėnesį, suma. Kitos mirusiam vienišo asmens išmokos gavėjui priklausančios vienišo asmens išmokos sumos, kurios jam nebuvo išmokėtos dėl mirties, išmokamos mirusio asmens įpėdiniams, kuriems paveldėjimo tvarka perėjo mirusio asmens turtas ir kurie pateikė paveldėjimo teisės liudijimą ar patvirtintą jo kopiją, jeigu informacijos ir (ar) duomenų apie asmenis, kuriems paveldėjimo tvarka perėjo mirusio asmens turtas, nėra valstybės registruose (kadastruose), žinybiniuose registruose, valstybės informacinėse sistemose ir kitose informacinėse sistemose, finansuojamose iš valstybės biudžeto ar savivaldybių biudžetų ir (ar) valstybės pinigų fondų.

### x6ee14f6d6e7
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-05-27 | limit: 2005-07-01, adopted: 2021-05-27
Adopted / register number of the citing law: Lietuvos Respublikos vienišo asmens išmokos įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
47^1 straipsnis. Akcijų suteikimas
1. Akcijos gali būti suteikiamos bendrovės, patronuojančios ar dukterinės bendrovės darbuotojams, įskaitant bendrovės, patronuojančios ar dukterinės bendrovės vadovą, bendrovės, patronuojančios ar dukterinės bendrovės stebėtojų tarybos nariams, valdybos nariams, kurie šias akcijas įgyja neatlygintinai arba iš dalies atlygintinai, šiame straipsnyje nustatyta tvarka. Akcijos gali būti suteikiamos tik fiziniams asmenims. Akcijos negali būti suteikiamos asmeniui, kuris yra bendrovės, patronuojančios ar dukterinės bendrovės akcininkas ir kuriam nuosavybės teise priklausančios akcijos suteikia 1/20 ar daugiau visų balsų. Kai akcijas suteikia bankas ar finansų maklerio įmonė, nustatant galimybę akcininkui šiame straipsnyje nustatyta tvarka suteikti akcijų ir tuo tikslu skaičiuojant akcininkui nuosavybės teise priklausančių akcijų suteikiamų balsų dydį, neįtraukiamos tos jam nuosavybės teise priklausančios akcijos, kurios skirtos kaip išmoka už veiklos rezultatus jam kaip darbuotojui, kurio profesinė veikla ir (ar) priimami sprendimai gali turėti reikšmingą įtaką prisiimamai rizikai.
2. Akcijos suteikiamos išleidžiant naują akcijų (paprastųjų akcijų, privilegijuotųjų akcijų ar darbuotojų akcijų statusą turinčių paprastųjų akcijų) emisiją arba perleidžiant bendrovės turimas savas akcijas.
3. Suteikti akcijas bendrovė gali šiais atvejais:
1) bendrovėje yra sudarytas rezervas akcijoms suteikti, kai akcijos suteikiamos išleidžiant naują akcijų emisiją. Rezervo akcijoms suteikti dydis turi būti ne mažesnis už suteikiamų akcijų emisijos kainų sumą, kai akcijos suteikiamos neatlygintinai, ir (ar) suteikiamų akcijų emisijos kainų sumos ir sumų, kurias už akcijas moka jas įgyjantys asmenys, skirtumą, kai akcijos suteikiamos iš dalies atlygintinai;
>>> 2) bendrovė turi įsigijusi savų akcijų šio Įstatymo [[54 straipsnyje]] nustatyta tvarka, kai akcijos suteikiamos perleidžiant bendrovės savas akcijas.
4. Akcijos suteikiamos vadovaujantis Akcijų suteikimo taisyklėmis. Akcijų suteikimo taisyklių rengimo iniciatyvos teisę turi bendrovės akcininkai, kuriems priklausančios akcijos suteikia ne mažiau kaip 1/20 visų balsų, bendrovės darbuotojų grupė, kuri sudaro ne mažiau kaip 1/3 visų bendrovės darbuotojų, taip pat bendrovės vadovas, valdyba, stebėtojų taryba. Akcijų suteikimo taisyklių rengimo iniciatoriai, išskyrus bendrovės vadovą, bendrovės vadovui pateikia paraišką, kurioje turi būti pagrindžiamas akcijų suteikimo darbuotojams ir (ar) organų nariams tikslingumas ir pateikiami pasiūlymai dėl Akcijų suteikimo taisyklių turinio. Bendrovės vadovas Akcijų suteikimo taisyklių projektą parengia ne vėliau kaip per 30 dienų nuo paraiškos gavimo bendrovėje dienos ir pateikia jį svarstyti valdybos, jeigu valdyba nesudaryta, – stebėtojų tarybos posėdyje, o jeigu nesudaryta ir stebėtojų taryba, – inicijuoja visuotinio akcininkų susirinkimo sušaukimą. Visuotinio akcininkų susirinkimo sprendimas dėl Akcijų suteikimo taisyklių patvirtinimo turi būti priimtas ne vėliau kaip per 6 mėnesius nuo paraiškos gavimo bendrovėje dienos arba nuo Akcijų suteikimo taisyklių projekto parengimo dienos, kai Akcijų suteikimo taisyklių rengimo iniciatorius yra bendrovės vadovas.
5. Akcijų suteikimo taisyklėse turi būti nustatyta:
1) suteikiamų akcijų klasė, nominali vertė;
2) asmenų grupės, kurioms suteikiamos akcijos;
3) būdas, kuriuo suteikiamos akcijos (neatlygintinai ir (ar) iš dalies atlygintinai) (toliau šiame straipsnyje – akcijų suteikimo būdas);
4) bendrovės organas (organai), kuris (kurie) priima sprendimą dėl akcijų suteikimo;
5) tvarka, kuria privalo vadovautis bendrovės organas, priimdamas sprendimą dėl akcijų suteikimo;
6) informacijos apie šių taisyklių taikymą pateikimo visuotiniam akcininkų susirinkimui tvarka;
7) susipažinimo su šiomis taisyklėmis tvarka, jeigu šios taisyklės nėra skelbiamos bendrovės interneto svetainėje.
6. Akcijų suteikimo taisyklėse gali būti nustatyta maksimali įstatinio kapitalo dalis, kurią gali sudaryti suteikiamos akcijos, akcijų suteikimo šaltinis (nauja akcijų emisija ir (ar) savų akcijų perleidimas), taip pat šio Įstatymo 15 straipsnio 1 dalies 2, 3 ir 6 punktuose nustatytų turtinių teisių apribojimai ir disponavimo suteiktomis akcijomis sąlygos (suvaržymai) bei šių apribojimų ir sąlygų (suvaržymų) taikymo terminai.
7. Akcijų suteikimo taisyklės gali būti nuolatinio pobūdžio arba jų taikymas gali būti apibrėžtas konkrečiu laikotarpiu ar įvykiu, kuris nurodomas Akcijų suteikimo taisyklėse.
8. Kai Akcijų suteikimo taisyklėse nurodoma, kad akcijos gali būti suteikiamos iš dalies atlygintinai, Akcijų suteikimo taisyklėse papildomai nurodoma apmokėjimo už akcijas tvarka, nurodant, kokią akcijos nominalios vertės dalį (sumą) turi apmokėti ją įgyjantis asmuo, arba nustatoma šios dalies (sumos) apskaičiavimo tvarka.
9. Kai Akcijų suteikimo taisyklėse nurodoma, kad akcijos gali būti suteikiamos neatlygintinai arba iš dalies atlygintinai, Akcijų suteikimo taisyklėse turi būti nustatyta akcijų suteikimo būdo pasirinkimo tvarka.
10. Jeigu Akcijų suteikimo taisyklėse nurodytos kelios asmenų grupės, kurioms suteikiamos akcijos ir atitinkamai keli bendrovės organai, kurie turi teisę priimti sprendimą dėl akcijų suteikimo, šiose taisyklėse turi būti aiškiai atskirta šių bendrovės organų kompetencija.
11. Sprendimo dėl akcijų suteikimo negali priimti bendrovės organas, kurio nariams akcijos suteikiamos.
12. Akcijų suteikimo taisyklės skelbiamos bendrovės interneto svetainėje arba sudaroma galimybė bendrovės akcininkams, darbuotojams ir (ar) organų nariams ir, jeigu taip nustatyta šiose taisyklėse, kitiems asmenims su jomis susipažinti bendrovės buveinėje. Kai Akcijų suteikimo taisyklėse nustatomos disponavimo suteiktomis akcijomis sąlygos (suvaržymai), šių sąlygų (suvaržymų) faktą patvirtinantis dokumentas pateikiamas juridinių asmenų registro duomenų tvarkytojui per 10 darbo dienų nuo visuotinio akcininkų susirinkimo sprendimo dėl Akcijų suteikimo taisyklių patvirtinimo dienos.
13. Šio straipsnio nuostatos netaikomos bendrovėms, kurių akcijos ar dalis akcijų, suteikiančių daugiau kaip 1/2 visų balsų šių bendrovių visuotiniame akcininkų susirinkime, priklauso valstybei ar savivaldybei nuosavybės teise, taip pat šių bendrovių dukterinėms bendrovėms.

### d7e1e1217a6e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 47^1 str. 3 d. 2 p. siunčia į 54 str., o 54 str. 2^1 d. ( akcinių bendrovių įstatymas) siunčia atgal į 47^1 str.
Reference: „54 straipsnyje“ at 47^1 str. 3 d. 2 p.
The other provision (54 str. 2^1 d.): Bendrovė savas akcijas gali įgyti bendrovės valdybos (jeigu ji nesudaroma, – bendrovės vadovo) sprendimu, jeigu šiais veiksmais siekiama sudaryti sąlygas suteikti bendrovės akcijų bendrovės, patronuojančios ar dukterinės bendrovės darbuotojams šio Įstatymo 47^1 straipsnyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
3 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 6 straipsnio pakeitimas
1. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 6 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Asmenims, kuriems mokamos netekto darbingumo (invalidumo) pensijos ir kurie gaudami šią pensiją nuo 2018 m. sausio 1 d. sukanka senatvės pensijos amžių ir įgyja teisę gauti senatvės pensiją, mokama didesnioji iš šių pensijų: arba senatvės pensija, apskaičiuota šio įstatymo 17 ir 18 straipsniuose nustatyta tvarka, arba senatvės pensija neįgaliajam, apskaičiuota šio įstatymo 34 straipsnyje nustatyta tvarka. Kartu su senatvės pensija, skiriama ir mokama pagal šio įstatymo 14 straipsnį arba 20 straipsnį, ar senatvės pensija neįgaliajam, apskaičiuota pagal šio įstatymo 34 straipsnį, pensijų kaupime dalyvavusiems asmenims mokama kaupiamoji pensijų išmoka pagal Pensijų kaupimo įstatymo nuostatas. Kartu su senatvės pensija, senatvės pensija neįgaliajam ar netekto darbingumo pensija gali būti mokamos našlių ir (ar) našlaičių pensijos, jeigu įstatymuose nenustatyta kitaip. Asmenims, tuo pačiu metu turintiems teisę gauti ir netekto darbingumo (invalidumo) pensiją, ir senatvės pensiją, mokama viena iš šių pensijų.“
2. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 6 straipsnio 3 dalį ir ją išdėstyti taip:
>>> „3. Asmenims, turintiems teisę gauti arba gaunantiems valstybines maitintojo netekimo pensijas ar valstybines socialinio draudimo maitintojo netekimo pensijas už mirusį iki 1994 m. gruodžio 31 d. maitintoją ir tuo pačiu metu turintiems teisę gauti socialinio draudimo senatvės, netekto darbingumo, invalidumo, ištarnauto laiko, našlių arba našlaičių pensiją, mokama jų pasirinkimu viena iš šių pensijų, išskyrus našlaičių pensiją, kuri mokama kartu su maitintojo netekimo pensija už kitą mirusį iki 1994 m. gruodžio 31 d. tėvą (motiną).“

### x3ca04e59bcc
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xf5031594215
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
6 straipsnis. 16 straipsnio pakeitimas
1. Pakeisti 16 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Asmenims, nestojusiems tarnauti arba nepriimtiems į Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemų, Specialiųjų tyrimų tarnybos, Kalėjimų departamento ar jam pavaldžių įstaigų bei valstybės įmonių pareigūnus ir karius, muitinės, Vadovybės apsaugos tarnybos pareigūnus, pareigūnų ir karių valstybinės pensijos šio įstatymo nustatyta tvarka neskiriamos.“
2. Pakeisti 16 straipsnio 3 dalį ir ją išdėstyti taip:
>>> „3. Asmenims, priimtiems tarnauti Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemose, Specialiųjų tyrimų tarnybos, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnais ir kariais, muitinės, Vadovybės apsaugos tarnybos pareigūnais, tarnybos laikui pensijai skirti prilyginami šie laikotarpiai, buvę iki 1995 m. sausio 1 d.:
>>> 1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laikas iki 1990 m. kovo 11 d. ir faktinis tarnybos SSRS vidaus reikalų ministerijos vidaus kariuomenės padaliniuose, vykdžiusiuose Lietuvos Respublikos teritorijoje veikusių pataisos reikalų sistemos įstaigų apsaugą ir kontrolę, Lietuvoje veikusių SSRS karinių komisariatų pašauktų asmenų prievartinės būtinosios karinės tarnybos SSRS ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose laikas po 1990 m. kovo 11 d., jeigu asmuo už jį negauna kitos valstybės pensijos;
2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno ar kario pareigoms;
3) darbo laikas, išdirbtas profesionaliosios priešgaisrinės apsaugos padalinių vadovais, gaisrininkais, gaisrininkais vairuotojais Darbo sutarties įstatymo pagrindais, jeigu vėliau šie darbuotojai buvo paskirti sukarintos priešgaisrinės apsaugos pareigūnais;
4) tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;
5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuose;
>>> 6) viena tarnybos ar darbo diena Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d., Lietuvos Respublikos vadovybės apsaugos tarnyboje nuo 1990 m. balandžio 11 d. iki 1990 m. birželio 7 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – skaičiuojama kaip trys tarnybos dienos;
>>> 7) asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valstybių mokyklose laikas. Į tarnybos laiką pensijai skirti taip pat įskaitoma pusė mokymosi kitose aukštosiose, aukštesniosiose ir specialiosiose vidurinėse mokyklose laiko, jeigu tarp mokslo baigimo ir stojimo į tarnybą nepraėję 3 mėnesiai. Į 3 mėnesių terminą neįskaičiuojamas ligos, nėštumo ir gimdymo atostogų (moterims, kurios neturėjo teisės į nėštumo ir gimdymo atostogas, – laikotarpis, apimantis 70 kalendorinių dienų iki gimdymo ir 56 kalendorines dienas po gimdymo (komplikuoto gimdymo atveju arba gimus dviem ar daugiau vaikų – 70 kalendorinių dienų), taip pat iki 1995 m. sausio 1 d. prievolės būdu atliktos tikrosios krašto apsaugos tarnybos ar dalyvavimo kariniuose mokymuose laikas.“

### x28728c226cf
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2020-05-07 | limit: 1995-01-01, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x09e8033aed4
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2020-05-07 | limit: 1990-03-11, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xff1afb4502b
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2020-05-07 | limit: 1991-08-23, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x302a179c8b6
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2020-05-07 | limit: 1991-08-23, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x188b612fb8d
Tool says: a time limit has passed.
Details: terminas 1990-06-07 ankstesnis už priėmimo datą 2020-05-07 | limit: 1990-06-07, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xabfde2b78df
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2020-05-07 | limit: 1991-08-23, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xb0db5da4d9e
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2020-05-07 | limit: 1991-12-31, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x8f0308b7667
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2020-05-07 | limit: 1991-12-02, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
52 straipsnis. Teismo posėdžio eigos fiksavimas
¶1 Nagrinėjant bylą žodinio proceso tvarka, daromas Konstitucinio Teismo posėdžio garso įrašas. Konstitucinio Teismo posėdžio garso įrašas yra laikomas Konstitucinio Teismo posėdžio protokolu ir yra sudedamoji bylos dalis. Konstituciniam Teismui nutarus, rašomas ir Konstitucinio Teismo posėdžio protokolas. Protokolą rašo posėdžio sekretorius.
¶2 Konstitucinio Teismo posėdžio protokole nurodoma:
1) posėdžio vieta ir data, jo pradžios ir pabaigos laikas;
2) posėdžio pirmininko vardas, pavardė ir pareigos;
3) dalyvaujančių teisėjų vardai ir pavardės, posėdžio sekretoriaus vardas ir pavardė;
4) nagrinėjamas klausimas;
5) duomenys apie dalyvaujančius byloje asmenis;
6) dalyvaujantys liudytojai ir ekspertai;
7) kiti posėdyje dalyvaujantys oficialūs asmenys;
8) Konstitucinio Teismo veiksmų nuosekli tvarka ir jų rezultatai;
9) Konstitucinio Teismo sprendimai;
10) dalyvaujančių byloje asmenų paaiškinimai ir kalbos;
11) įrašas apie liudytojų ir ekspertų įspėjimą dėl atsakomybės;
12) liudytojų ir ekspertų parodymai;
13) dalyvaujantiems byloje asmenims, liudytojams ir ekspertams pateikti klausimai ir atsakymai į juos;
14) dokumentų ir kitų įrodymų apžiūros duomenys;
15) ginčų turinys;
16) faktai, kuriuos dalyvaujantys byloje asmenys prašė pažymėti protokole;
17) tvarkos pažeidimai, kiti nepagarbos Konstituciniam Teismui faktai, taip pat įspėjimai, baudos ir kitos procesinės poveikio priemonės;
18) kad nutarimas ar kitas sprendimas perskaitytas garsiai.
¶3 Protokole turi būti kuo tiksliau ir išsamiau atspindėta Konstitucinio Teismo posėdžio eiga ir visos kalbos. Raštu pateikti ir pasirašyti liudytojų parodymai, ekspertų išvados, kitų proceso dalyvių paaiškinimai pridedami prie bylos. Žodžiu apklaustas liudytojas savo parodymus gali pateikti ir raštu. Jie pridedami prie bylos.
>>> ¶4 Konstitucinio Teismo posėdžio protokolas turi būti surašytas per 2 darbo dienas baigus ar atidėjus posėdį. Protokolą pasirašo Konstitucinio Teismo pirmininkas ir posėdžio sekretorius.

### 1e89d982720a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

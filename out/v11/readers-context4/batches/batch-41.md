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

## Lietuvos Respublikos odontologijos praktikos ir burnos priežiūros praktikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. Teisės verstis odontologijos ir burnos priežiūros praktika įgijimas ir įgyvendinimas
1. Verstis odontologijos praktika Lietuvos Respublikoje turi teisę odontologas, turintis šio įstatymo nustatyta tvarka išduotą galiojančią odontologijos praktikos licenci […]
2. Verstis burnos priežiūros praktika Lietuvos Respublikoje turi teisę burnos priežiūros specialistas, turintis šio įstatymo nustatyta tvarka išduotą galiojančią burnos p […]
3. Odontologas ar burnos priežiūros specialistas, profesinę kvalifikaciją įgijęs kitoje Europos Sąjungos valstybėje narėje, Šveicarijos Konfederacijoje ar valstybėje, pas […]
14. Už odontologijos praktikos ir burnos priežiūros praktikos licencijos išdavimą imama licencijas išduodančios institucijos nustatyta tvarka patvirtinto dydžio įmoka; ši […]
5. Licencija išduodama pagal įgytą odontologo ar burnos priežiūros specialisto profesinę kvalifikaciją.
6. Licencija išduodama neterminuotam laikui, jeigu yra įvykdytos licencijos išdavimo sąlygos:
1) odontologas ar burnos priežiūros specialistas turi teisę dirbti Lietuvos Respublikoje;
2) odontologo ar burnos priežiūros specialisto valstybinės kalbos mokėjimo lygis atitinka Vyriausybės nustatytus reikalavimus;
3) odontologas ar burnos priežiūros specialistas yra įgijęs kvalifikacinį laipsnį ir profesinę kvalifikaciją šio įstatymo 3 ar 4 straipsnyje nustatyta tvarka;
4) odontologas ar burnos priežiūros specialistas neserga trukdančiomis verstis odontologijos ar burnos priežiūros praktika ligomis, kurių sąrašą nustato sveikatos apsaugos ministras (toliau – ligų sąrašas);
5) odontologui ar burnos priežiūros specialistui įsiteisėjusiu teismo nuosprendžiu nėra atimta teisė verstis odontologijos ar burnos priežiūros praktika;
6) teismas nėra pripažinęs odontologo ar burnos priežiūros specialisto neveiksniu asmens sveikatos priežiūros paslaugų teikimo srityje arba ribotai veiksniu asmens sveikatos priežiūros paslaugų teikimo srityje;
7) odontologas ar burnos priežiūros specialistas sveikatos apsaugos ministro nustatyta tvarka tobulino savo profesinę kvalifikaciją, jeigu po kvalifikacinio laipsnio ir profesinės kvalifikacijos įgijimo praėjo daugiau kaip dveji metai;
>>> 8) odontologas ar burnos priežiūros specialistas įvykdė šio įstatymo [[7 straipsnyje]] nustatytus reikalavimus, jeigu licencijos galiojimas jam buvo panaikintas.
7. Jeigu licencijai įgyti pateikiami užsienio valstybės dokumentai, pateikiamas ir jų vertimas į lietuvių kalbą, patvirtintas jį atlikusio vertėjo parašu.
8. Odontologas ar burnos priežiūros specialistas, siekiantis gauti licenciją, licencijas išduodančiai institucijai pateikia deklaraciją apie ketinimą verstis odontologijo […]
9. Odontologas ar burnos priežiūros specialistas, siekiantis gauti licenciją, licencijas išduodančiai institucijai pateikia paraišką išduoti licenciją (toliau – paraiška) […]
1) ne vėliau kaip per 3 mėnesius, jeigu odontologui ar burnos priežiūros specialistui taikytina kitoje valstybėje narėje įgytos profesinės kvalifikacijos pripažinimo proc […]
2) ne vėliau kaip per 30 dienų, jeigu odontologui ar burnos priežiūros specialistui netaikytina įgytos profesinės kvalifikacijos pripažinimo procedūra.
10. Į šio straipsnio 9 dalies 1 ir 2 punktuose nurodytus terminus neįskaičiuojamas šio įstatymo 6 straipsnio 1 dalies 1 punkte nurodytas trūkumų šalinimo laikotarpis.
11. Pareiškėjų ir licencijų turėtojų asmens duomenys (įskaitant ir asmens kodą bei sveikatos duomenis) tvarkomi šiame įstatyme ir licencijavimo taisyklėse nustatyta tvark […]
12. Licencijas išduodanti institucija, siekdama užtikrinti pacientų teisę į tinkamas ir kokybiškas odontologinės priežiūros (pagalbos) bei burnos priežiūros paslaugas ir  […]
13. Licencijas išduodančios institucijos sprendimai atsisakyti išduoti licenciją, atsisakyti patikslinti licencijos duomenis, sustabdyti licencijos galiojimą, atsisakyti  […]
14. Už odontologijos praktikos ir burnos priežiūros praktikos licencijos išdavimą imama nustatyto dydžio valstybės rinkliava.

### 7323a8b4144d
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 6 d. 8 p. siunčia į 7 str., o 7 str. 1 d. ( odontologijos praktikos ir burnos priežiūros prak) siunčia atgal į 5 str. 6 d.
Reference: „7 straipsnyje“ at 5 str. 6 d. 8 p.
The other provision (7 str. 1 d.): Odontologas ar burnos priežiūros specialistas, kurio licencijos galiojimas buvo panaikintas, dėl naujos licencijos pagal bet kurią įgytą profesinę kvalifikaciją išdavimo gali kreiptis licencijavimo taisyklėse nustatyta tvarka pateikdamas paraišką ir licencijai gauti reikalingus dokumentus, patvirtinančius atitiktį šio įstatymo 5 straipsnio 6 dalyje nurodytoms licencijos išdavimo sąlygoms:
Adopted / register number of the citing law: Lietuvos Respublikos odontologijos praktikos ir burnos priežiūros praktikos įstatymas

---

## LIETUVOS RESPUBLIKOS PENSIJŲ KAUPIMO ĮSTATYMO NR. IX-1691 1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 
Citing article, whole:
3 straipsnis. 4 straipsnio pakeitimas
1. Pakeisti 4 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Teisę tapti dalyviu turi asmenys, kurie turi draudžiamųjų pajamų, nuo kurių privalomai skaičiuojamos pensijų socialinio draudimo įmokos, taip pat asmenys, pagal Lietuvos Respublikos Europos Sąjungos institucijų darbuotojų ir Europos Parlamento narių pensinių teisių išsaugojimo ir perkėlimo įstatymą turintys teisę pervesti lėšas iš Europos Sąjungos institucijų pensijų sistemos, išskyrus asmenis, kurie jau yra sukakę Socialinio draudimo pensijų įstatyme nustatytą socialinio draudimo senatvės pensijos amžių (toliau – senatvės pensijos amžius).“
2. Pakeisti 4 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Pensijų kaupimas prasideda asmenį jo sudarytos pensijų kaupimo sutarties pagrindu įregistravus Dalyvių ir sutarčių registre. Pensijų kaupimo bendrovė neturi teisės atsisakyti sudaryti pensijų kaupimo sutarties su asmeniu, kuris pagal šio straipsnio 1 dalį turi teisę dalyvauti pensijų kaupime.“
3. Papildyti 4 straipsnio 8 dalį 5 punktu:
„5) dalyviui šio įstatymo 29^1 straipsnio 1 ir 2 dalyse nustatyta tvarka išmokamas jo vardu pensijų fonde sukauptas pensijų turtas, jeigu yra bent vienas iš šių pagrindų:
a) dalyviui išduotas siuntimas paliatyviosios pagalbos asmens sveikatos priežiūros paslaugoms gauti;
b) dalyvis serga sunkia liga, dėl kurios jo dalyvavimas pensijų kaupime tampa itin sunkus ar betikslis ir kuri įtraukta į sveikatos apsaugos ministro ir socialinės apsaugos ir darbo ministro patvirtintą ligų sąrašą;
>>> c) dalyviui nustatytas 70 procentų ir didesnis netektas dalyvumas (iki 2023 m. gruodžio 31 d. – 70 procentų ir didesnis netektas darbingumas; iki 2005 m. birželio 30 d. – I invalidumo grupė);“.
4. Papildyti 4 straipsnio 8 dalį 6 punktu:
„6) dalyviui, kuriam iki senatvės pensijos amžiaus sukakties dienos liko 5 ar mažiau metų, jo vardu pensijų fonde sukauptas pensijų turtas, lygus 50 procentų šio įstatymo 29 straipsnio 4 dalyje nustatyta tvarka apskaičiuoto pensijų turto dydžio, nuo kurio priklauso dalyviui mokėtinos pensijų išmokos rūšis, ar už jį mažesnis, išmokamas šio įstatymo 29^1 straipsnio 5 dalyje nustatyta tvarka (toliau – turto išmokėjimas priešpensinio amžiaus asmeniui).“

### xfe38b59c731
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-06-26 | limit: 2023-12-31, adopted: 2025-06-26
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PENSIJŲ KAUPIMO ĮSTATYMO NR. IX-1691 1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 STRAIPSNIŲ, V SKYRIAUS PAVADINIMO

### x69f13781a62
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2025-06-26 | limit: 2005-06-30, adopted: 2025-06-26
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PENSIJŲ KAUPIMO ĮSTATYMO NR. IX-1691 1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 STRAIPSNIŲ, V SKYRIAUS PAVADINIMO

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
111 straipsnis. Priežiūros institucijos taikomos poveikio priemonės
1. Priežiūros institucija taiko šias poveikio priemones:
1) viešai paskelbia apie šio įstatymo ir kitų šio įstatymo įgyvendinamųjų teisės aktų pažeidimą ir jį padariusį asmenį;
2) įspėja dėl šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimo ir nurodo per nustatytą terminą nutra […]
3) skiria šio įstatymo nustatytas pinigines baudas;
4) paskiria laikinąjį atstovą veiklos priežiūrai;
5) įpareigoja finansų maklerio įmonę pakeisti vadovą;
6) sustabdo licencijos teikti vieną, kelias ar visas investicines paslaugas galiojimą tol, kol yra pagrindas sustabdyti licenciją;
7) panaikina licencijos teikti vieną, kelias ar visas investicines paslaugas galiojimą;
>>> 8) finansų maklerio įmonei, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas, paskiria laikinąjį administratorių;
9) panaikina centriniam depozitoriumui išduotą licenciją;
10) laikinai uždraudžia centrinio depozitoriumo valdymo organo nariui, finansų maklerio įmonės stebėtojų tarybos nariui, finansų maklerio įmonės valdymo organo nariui, fi […]
11) kai šiurkštūs pažeidimai padaryti pakartotinai per vienus metus nuo sprendimo, kuriuo buvo paskirta poveikio priemonė, įsigaliojimo dienos, uždraudžia bet kuriam cent […]
12) reikalauja per nustatytą terminą nutraukti teisės akto pažeidimą ir užtikrinti, kad jis nesikartotų;
13) rinkos operatoriaus ar finansų maklerio įmonės vadovui ar kitam fiziniam asmeniui, kuris laikomas atsakingu už šio įstatymo, Reglamento (ES) Nr. 596/2014 ar Reglament […]
14) jeigu pakartotinai per vienus metus nuo sprendimo, kuriuo buvo paskirta poveikio priemonė, įsigaliojimo dienos padaromi šio įstatymo, Reglamento (ES) Nr. 600/2014 ar  […]
15) uždraudžia vadovo pareigas finansų maklerio įmonėje einančiam asmeniui ar kitam fiziniam asmeniui, kuris laikomas atsakingu už Reglamento (ES) Nr. 596/2014 pažeidimą, […]
16) dėl Reglamento (ES) Nr. 2015/2365 pažeidimo laikinai uždraudžia Reglamentą (ES) Nr. 2015/2365 pažeidusiam vadovui ar kitam atsakingam asmeniui atlikti vadovaujamas fu […]
17) laikinai sustabdo (apriboja) finansų maklerio įmonės akcininko balsavimo teisę;
18) laikinai uždraudžia finansų maklerio įmonei būti reguliuojamos rinkos arba daugiašalės prekybos sistemos nare arba dalyve, organizuotos prekybos sistemos kliente.
19) dėl Reglamento (ES) 2020/1503 pažeidimo uždraudžia šį reglamentą pažeidusiam sutelktinio finansavimo paslaugų teikėjo valdymo organo nariui ar kitam fiziniam asmeniui […]
20) pagrindinei sandorio šaliai paskiria, laikydamasi Reglamente (ES) 2021/23 nustatytų sąlygų, laikinąjį administratorių.
2. Taikant šio straipsnio 1 dalies 11 punktą, šiurkščiu pažeidimu laikomi centrinio depozitoriumo valdymo organo nario, finansų maklerio įmonės stebėtojų tarybos nario, f […]
3. Priežiūros institucija kiekvienais metais pateikia Europos vertybinių popierių ir rinkų institucijai apibendrintą informaciją apie visas poveikio priemones, pritaikyta […]
4. Priežiūros institucija, viešai paskelbusi informaciją apie pritaikytą poveikio priemonę, tuo pačiu metu apie tai praneša Europos vertybinių popierių ir rinkų instituci […]
5. Priežiūros institucija pateikia Europos bankininkystės institucijai informaciją apie visas šiame įstatyme numatytas poveikio priemones, pritaikytas nustačius Reglament […]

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

OLDER EDITION (2018-06-15) of the citing provision (111 str. 1 d. 8 p.):
1. Priežiūros institucija taiko šias poveikio priemones:
1) viešai paskelbia apie šio įstatymo ir kitų šio įstatymo įgyvendinamųjų teisės aktų pažeidimą ir jį padariusį asmenį;
2) įspėja dėl veiklos trūkumų bei pažeidimų ir nustatyto jų pašalinimo terminus;
3) skiria šio įstatymo nustatytas pinigines baudas;
4) paskiria laikinąjį atstovą veiklos priežiūrai;
5) įpareigoja finansų maklerio įmonę pakeisti vadovą;
6) sustabdo licencijos teikti vieną, kelias ar visas investicines paslaugas galiojimą tol, kol yra pagrindas sustabdyti licenciją;
7) panaikina licencijos teikti vieną, kelias ar visas investicines paslaugas galiojimą;
8) finansų maklerio įmonei, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, paskiria laikinąjį administratorių;
9) panaikina centriniam depozitoriumui išduotą licenciją;
10) laikinai uždraudžia centrinio depozitoriumo valdymo organo nariui, finansų maklerio įmonės stebėtojų tarybos nariui, finansų maklerio įmonės valdymo organo nariui, finansų maklerio įmonės vadovui, kitos valstybės narės finansų maklerio įmonės filialo vadovui arba kitam atsakingam asmeniui, lyginamojo indekso administratoriaus arba prižiūrimo duomenų teikėjo atsakingam asmeniui atlikti vadovaujamas funkcijas. Centrinio depozitoriumo valdymo organo nariui, finansų maklerio įmonės stebėtojų tarybos nariui, finansų maklerio įmonės valdymo organo nariui, finansų maklerio įmonės vadovui, kitos valstybės narės finansų maklerio įmonės filialo vadovui ar kitam atsakingam asmeniui, lyginamojo indekso administratoriaus arba prižiūrimo duomenų teikėjo atsakingam asmeniui pateikus dokumentus, kuriais įrodoma, kad nebėra aplinkybių, dėl kurių jam buvo laikinai neleista atlikti vadovaujamų funkcijų (arba priežiūros institucijai atlikus patikrinimą ir tai nustačius), priežiūros institucijos sprendimu laikinas draudimas nedelsiant, bet ne vėliau kaip per 5 darbo dienas nuo tos dienos, kai priežiūros institucija nustato, kad pagrindas išnyko, panaikinamas;
11) kai šiurkštūs pažeidimai padaryti pakartotinai per vienus metus nuo sprendimo, kuriuo buvo paskirta poveikio priemonė, įsigaliojimo dienos, uždraudžia bet kuriam centrinio depozitoriumo valdymo organo nariui, finansų maklerio įmonės stebėtojų tarybos nariui, finansų maklerio įmonės valdymo organo nariui, finansų maklerio įmonės vadovui, kitos valstybės narės finansų maklerio įmonės filialo vadovui arba kitam fiziniam asmeniui, kuris laikomas atsakingu, atlikti vadovaujamas funkcijas;
12) reikalauja per nustatytą terminą nutraukti teisės akto pažeidimą ir užtikrinti, kad jis nesikartotų;
13) rinkos operatoriaus ar finansų maklerio įmonės vadovui ar kitam fiziniam asmeniui, kuris laikomas atsakingu už šio įstatymo, Reglamento (ES) Nr. 596/2014 ar Reglamento (ES) Nr. 600/2014 pažeidimą, laikinai uždraudžia eiti rinkos operatoriaus ar finansų maklerio įmonės vadovo pareigas;
14) jeigu pakartotinai per vienus metus nuo sprendimo, kuriuo buvo paskirta poveikio priemonė, įsigaliojimo dienos padaromi šio įstatymo, Reglamento (ES) Nr. 600/2014 ar Reglamento (ES) Nr. 596/2014 14 ir 15 straipsnių pažeidimai, rinkos operatoriaus ar finansų maklerio įmonės vadovui ar kitam fiziniam asmeniui, kuris laikomas atsakingu už pažeidimą, uždraudžia eiti rinkos operatoriaus ar finansų maklerio įmonės vadovo pareigas;
15) uždraudžia vadovo pareigas finansų maklerio įmonėje einančiam asmeniui ar kitam fiziniam asmeniui, kuris laikomas atsakingu už Reglamento (ES) Nr. 596/2014 pažeidimą, ne ilgiau kaip 3 […]

### 63ad9670586f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 111 str. 1 d. 8 p.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

---

## LIETUVOS RESPUBLIKOS ENERGETIKOS ĮSTATYMO NR. IX-884 2, 4, 8, 15, 16, 16^1, 19, 19^1, 22, 23, 24^1, 25, 26, 28, 31, 32, 34, 34^1, 36, 37 STRAIPSNIŲ PAKEITIMO IR
Citing article, whole:
21 straipsnis. 37 straipsnio pakeitimas
¶1 Pakeisti 37 straipsnio 1 dalį ir ją išdėstyti taip:
>>> ¶2 „1. Energetikos įmonės, gavusios vartotojų (fizinių ar juridinių asmenų) prašymą, Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka ir sąlygomis išperka arba eksploatuoja vartotojams nuosavybės teise priklausančius ir jų lėšomis iki 2002 m. liepos 1 d. įrengtus bendrai naudojamus energetikos objektus, skirtus energijai perduoti ir (ar) skirstyti. Energetikos įmonė ir prašymą pateikęs vartotojas tarpusavio sutarimu derina vartotojams nuosavybės teise priklausančių ir jų lėšomis iki 2002 m. liepos 1 d. įrengtų bendrai naudojamų energetikos objektų išpirkimo ar eksploatavimo tvarką ir sąlygas, kiek tai neprieštarauja Vyriausybės ar jos įgaliotos institucijos nustatytiems reikalavimams. Jeigu energetikos įmonė ir vartotojas nesusitaria dėl energetikos objektų išpirkimo ar eksploatavimo tvarkos ir sąlygų, energetikos įmonė ir (ar) vartotojas gali kreiptis į Tarybą dėl šios tvarkos ir sąlygų nustatymo. Taryba, nustatydama energetikos objektų išpirkimo ar eksploatavimo tvarką ir sąlygas, vadovaujasi sąžiningumo, protingumo ir teisingumo reikalavimais bei atitinkamais energetikos srities teisės aktais.“

### xd9d0299ec07
Tool says: a time limit has passed.
Details: terminas 2002-07-01 ankstesnis už priėmimo datą 2019-02-14 | limit: 2002-07-01, adopted: 2019-02-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ENERGETIKOS ĮSTATYMO NR. IX-884 2, 4, 8, 15, 16, 16^1, 19, 19^1, 22, 23, 24^1, 25, 26, 28, 31, 32, 34, 34^1, 36, 37 STRAIPSNIŲ PAKEITIMO IR 9 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALI

### x9f69c907e21
Tool says: a time limit has passed.
Details: terminas 2002-07-01 ankstesnis už priėmimo datą 2019-02-14 | limit: 2002-07-01, adopted: 2019-02-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ENERGETIKOS ĮSTATYMO NR. IX-884 2, 4, 8, 15, 16, 16^1, 19, 19^1, 22, 23, 24^1, 25, 26, 28, 31, 32, 34, 34^1, 36, 37 STRAIPSNIŲ PAKEITIMO IR 9 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALI

---

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, whole:
50 straipsnis. Iki šio įstatymo įsigaliojimo paskirtų senatvės ir netekto darbingumo (invalidumo) pensijų dydžių tikslinimas
>>> 1. Jei pateikiami papildomi stažo ir (ar) darbo užmokesčio duomenys už laikotarpius, buvusius iki pensijos paskyrimo, asmens, kuriam senatvės ar netekto darbingumo (invalidumo) pensija buvo paskirta iki šio įstatymo įsigaliojimo, pensijos bendroji ir (ar) individualioji dalys (šio įstatymo 45, 46, 47 ir 48 straipsniai) nustatomos iš naujo, atsižvelgiant į papildomus stažo ir (ar) darbo užmokesčio (asmens draudžiamųjų pajamų koeficiento) duomenis. Duomenis apie iki 1994 m. sausio 1 d. turėtą darbo užmokestį galima pateikti tik tuo atveju, jeigu 2017 m. gruodžio 31 d. pagal tuo metu galiojusių teisės aktų nuostatas senatvės ar netekto darbingumo (invalidumo) pensijos papildoma dalis buvo sudaryta iš dviejų atskirų dalių.
2. Jei atsižvelgiant į naujai pateiktus duomenis senatvės ar netekto darbingumo (invalidumo) pensijos bendrosios ir (ar) individualiosios dalių dydžiai padidėja, naujo dydžio senatvės ar netekto darbingumo (invalidumo) pensijos bendroji ir (ar) individualioji dalys (dalis) pradedamos (pradedama) mokėti nuo mėnesio, einančio po to mėnesio, kurį asmuo pateikė naujus duomenis (visus būtinus dokumentus), pirmos dienos.
VII SKYRIUS
IKI ŠIO ĮSTATYMO ĮSIGALIOJIMO ĮGYTŲ TEISIŲ IŠSAUGOJIMAS

### xdb25edea867
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1994-01-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

---

## Lietuvos Respublikos Lietuvos kariuomenės drausmės statuto patvirtinimo įstatymas
Citing article, whole:
15 straipsnis. Kitos poveikio priemonės ir jų skyrimo ypatybės
1. Kitos poveikio priemonės yra vado (viršininko) taikomos poveikio priemonės, ugdančios karių atsakomybę, įgūdžius ir valią. Jų paskirtis – užkirsti kelią galimiems drausmės pažeidimams, suteikti vadui (viršininkui) galimybę auklėti ir mokyti karius laikytis drausmės ir nepriekaištingai atlikti pareigas.
2. Kitos poveikio priemonės yra šios:
1) įspėjimas;
2) papildomi kovinio rengimo pratimai.
3. Įspėjimas yra vado (viršininko) arba laipsniu aukštesnio kario nurodymas žemesnio laipsnio kariui dėl jo daromų klaidų ir būtinumo pasitaisyti.
>>> 4. Papildomi kovinio rengimo pratimai yra poveikio priemonė, vado (viršininko) skiriama kariams, neįgijusiems pagal kovinio rengimo programą būtinų įgūdžių. Papildomų kovinio rengimo pratimų atlikimo tvarką ir leistiną maksimalią trukmę tvirtina Lietuvos kariuomenės vadas.
5. Kitos poveikio priemonės skiriamos žodžiu, jos nėra drausminės nuobaudos, todėl apie jų paskyrimą ir atlikimą įrašai karių asmens bylose ir tarnybos lapuose nedaromi.

### 2e35c2df15cf
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos kariuomenės drausmės statuto patvirtinimo įstatymas

---

## Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas
Citing article, whole:
13 straipsnis. Vartotojų asociacijos
1. Vartotojų asociacijos turi teisę:
1) tirti vartotojų nuomonę apie prekių ir paslaugų asortimentą, kokybę, prekybos ir paslaugų teikimo organizavimą;
2) tirti prekių ir paslaugų kokybę bandymų laboratorijose, taip pat pateikti prekes ir paslaugas ekspertizei ir tyrimams;
3) viešai skelbti vartotojų nuomonės tyrimų, prekių ir paslaugų ekspertizių ir bandymų tyrimų rezultatus;
4) teikti valstybės ir savivaldybių institucijoms pasiūlymus dėl vartotojų sveikatai pavojingų prekių gamybos ir paslaugų, pardavimo (teikimo) uždraudimo;
5) teikti pardavėjams ir paslaugų teikėjams pasiūlymus dėl vartotojų teisių apsaugos gerinimo;
6) šviesti vartotojus, leisti jiems skirtus leidinius, rengti laidas ir kt.;
7) atstovauti vartotojams nagrinėjant ginčus vartotojų ginčų sprendimo ne teisme tvarka;
8) gauti informaciją iš gamintojų, pardavėjų, paslaugų teikėjų apie parduodamų prekių ir teikiamų paslaugų kokybę ir kitus duomenis, reikalingus vartotojų teisėms ir interesams ginti;
9) gauti informaciją iš valstybės ir savivaldybių institucijų;
10) įgyvendinti vartotojų informavimo ir konsultavimo programas;
11) teikti pasiūlymus dėl vartotojų teisių apsaugos politikos formavimo ir dalyvauti ją įgyvendinant;
12) neteko galios 2020-07-01;
13) kitas įstatymų ir kitų teisės aktų nustatytas teises.
3. Savivaldybės turi teisę remti vartotojų asociacijas savivaldybės tarybos nustatyta tvarka.

### 6a483b83c5b3
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

---

## Lietuvos Respublikos finansų įstaigų įstatymas
Citing article, whole:


### 32a17abb551b
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos finansų įstaigų įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
228 straipsnis. Pagrindai pradėti apkaltos procesą
1. Teikti Seimui pradėti apkaltos procesą Konstitucijos 74 straipsnyje nurodytam asmeniui turi teisę ne mažesnė kaip 1/4 Seimo narių grupė, o šio statuto 78 straipsnio 3 dalyje nustatytu atveju ir Etikos ir procedūrų komisija.
2. Teikimas pradėti apkaltos procesą galimas, kai yra bent vienas iš šių pagrindų:
1) asmuo šiurkščiai pažeidė Konstituciją;
2) asmuo sulaužė priesaiką;
3) paaiškėjus, kad padarytas nusikaltimas.
>>> 3. Generalinis prokuroras, nustatęs, kad Konstitucijos 74 straipsnyje nurodytas asmuo yra įtariamas padaręs nusikaltimą, apie tai nedelsdamas praneša Seimui.
4. Jeigu įtariamas padaręs nusikaltimą Respublikos Prezidentas, Seimas šio statuto 232 straipsnyje nustatyta tvarka sudaro specialiąją tyrimo komisiją.
5. Išklausęs generalinio prokuroro pranešimą dėl kitų Konstitucijos 74 straipsnyje nurodytų asmenų, Seimas sprendžia, ar duoti sutikimą konkretų asmenį patraukti baudžiamojon atsakomybėn.
6. Tuo atveju, kai nusikaltimo padarymo faktas yra akivaizdus ir nusikaltimo padarymo faktą (kartu ir jį padariusį pareigūną) konstatuoti gali pats Seimas ir yra šio statuto 230 straipsnio 1 dalyje nurodytų subjektų siūlymas, Seimas taip pat sprendžia, ar šio statuto 232 straipsnio nustatyta tvarka sudaryti specialiąją tyrimo komisiją. Nusikaltimo padarymo faktas (kartu ir jį padaręs pareigūnas) gali būti laikomas akivaizdžiu tik tuo atveju, kai yra gauta (įgaliotos institucijos pateikta Seimui) patikima informacija, kad konkretus Konstitucijos 74 straipsnyje nurodytas asmuo užtiktas darantis nusikaltimą, ir dėl to, kad būtų galima konstatuoti apkaltai taikyti konstituciniu pagrindu „paaiškėjus, jog padarytas nusikaltimas“ svarbias aplinkybes – nusikaltimo padarymo faktą ir jį padariusį pareigūną, nėra būtinas įgaliotų teisinių institucijų, vykdančių ikiteisminį tyrimą, nagrinėjančių baudžiamąsias bylas, dalyvavimas; kitais atvejais, inter alia tuo atveju, kai nusikaltimas padarytas iki Konstitucijos 74 straipsnyje nurodytam asmeniui pradedant eiti pareigas, nusikaltimo padarymo faktas negali būti laikomas akivaizdžiu.“
7. Seimui gavus įsiteisėjusio išteisinamojo teismo nuosprendžio nuorašą arba sprendimo nutraukti baudžiamąją bylą nuorašą, Seimo Pirmininkas ar jo pavaduotojas nedelsdami su juo supažindina Seimo narius. Supažindinus Seimo narius su išteisinamuoju teismo nuosprendžiu ar sprendimu nutraukti baudžiamąją bylą, Seimas artimiausiame posėdyje priima nutarimą, kad nėra pagrindo pradėti apkaltos procesą.
8. Seimui gavus įsiteisėjusio apkaltinamojo teismo nuosprendžio nuorašą, Seimo Pirmininkas ar jo pavaduotojas nedelsdami su juo supažindina Seimo narius. Supažindinus Seimo narius su apkaltinamuoju teismo nuosprendžiu, apkaltos procesas vyksta šio statuto 239–242 straipsnių nustatyta tvarka.

### 90e2953da251
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas
Citing article, whole:
10 straipsnis. Etninės kultūros valstybinės globos finansavimo šaltiniai
1. Valstybės ir savivaldybių institucijų veikla, susijusi su etninės kultūros globa, finansuojama iš valstybės biudžeto, savivaldybių biudžetų ir kitų lėšų.
>>> 2. Kultūros bei Švietimo ir mokslo ministerijos išlaiko jų valdymo sričiai priskirtas etninės kultūros institucijas, finansuoja etninės kultūros programas.
3. Savivaldybės išlaiko jų globai priskirtas etninės kultūros institucijas, finansuoja savivaldybių etninės kultūros vertybių kaupimo, konservavimo, restauravimo, tyrimo bei populiarinimo programas.
>>> 4. Kultūros bei Švietimo ir mokslo ministerijos finansuoja etninės kultūros tyrimams skirtus renginius (konferencijas, simpoziumus ir pan.), etninės kultūros tyrinėtojų studijas bei dalyvavimą moksliniuose renginiuose užsienyje.
>>> 5. Kultūros bei Švietimo ir mokslo ministerijos, valstybės ir kiti mokslo bei kultūros fondai remia ekspertų aprobuotų etninės kultūros tęstinių leidinių, mokslo darbų, etninės kultūros reprezentavimui bei švietimui skirtų leidinių parengimą spaudai ir publikavimą, kino ir videofilmų, garso, vaizdo ir kompiuterinių įrašų rengimą, gamybą ir populiarinimą.
6. Kultūros ministerija finansuoja etnine kultūra pagrįstas etnografinių regionų šventes ir tarptautinius folkloro festivalius.
7. Savivaldybės finansuoja arba remia etnine kultūra pagrįstas miestų ir miestelių šventes, vietinius ir tarptautinius folkloro festivalius ir kitus etninės kultūros populiarinimui skirtus renginius.
8. Medijų rėmimo fondas, atsižvelgdamas į Etninės kultūros globos tarybos rekomendacijas, remia viešosios informacijos rengėjų ir (ar) skleidėjų projektus, skirtus etninei kultūrai populiarinti etninės kultūros periodiniuose leidiniuose.

### a05185551770
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

### 1bb7e9d3f4e4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

### ac94235c39ff
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:


### bdcfa7558cb0
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## LIETUVOS RESPUBLIKOS PENSIJŲ KAUPIMO ĮSTATYMO NR. IX-1691 3, 4, 10, 17, 23, 25 IR 27 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
7 straipsnis. 27 straipsnio pakeitimas
Pakeisti 27 straipsnį ir jį išdėstyti taip:
„27 straipsnis. Socialinio draudimo pensijų ir pensijų išmokų santykis
1. Asmenims, dalyvavusiems pensijų kaupime, individualiosios socialinio draudimo senatvės pensijos dalies dydis Socialinio draudimo pensijų įstatymo nustatyta tvarka proporcingai mažinamas.
2. Už laikotarpį, kai asmenys nedalyvavo pensijų kaupime, individualiosios socialinio draudimo senatvės pensijos dalies dydis nemažinamas.
>>> 3. Dalyviams, kuriems paskirta ir mokama socialinio draudimo netekto darbingumo (iki 2005 m. liepos 1 d. – invalidumo) pensija, sukakus senatvės pensijos amžių, skiriama socialinio draudimo senatvės pensija vadovaujantis šio straipsnio 1 ir 2 dalių nuostatomis.“

### xac776e79751
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2016-06-29 | limit: 2005-07-01, adopted: 2016-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PENSIJŲ KAUPIMO ĮSTATYMO NR. IX-1691 3, 4, 10, 17, 23, 25 IR 27 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos farmacijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
59^2^ straipsnis. Vaistinių preparatų, medicinos pagalbos priemonių ir (ar) asmens sveikatos priežiūros paslaugų, skirtų labai retoms būklėms gydyti, įsigijimo išlaidų kompensavimas
1. Labai retos būklės atvejų skaičius nustatomas remiantis Lietuvos Respublikos teisės aktuose numatytų registrų ir (ar) elektroninių stebėsenos sistemų duomenimis, o tai […]
2. Vaistinio preparato, medicinos pagalbos priemonės ir (ar) asmens sveikatos priežiūros paslaugos išlaidos, kurios nekompensuojamos kitais būdais, kompensuojamos šiame s […]
1) labai retoms būklėms gydyti išlaidų kompensavimo komisija (toliau – Komisija) priima sprendimą konkrečiam pacientui kompensuoti vaistinio preparato, medicinos pagalbos […]
2) vaistinis preparatas, medicinos pagalbos priemonė ir (ar) asmens sveikatos priežiūros paslauga konkrečiai labai retai būklei gydyti Komisijos teikimu yra įtraukti į te […]
3. Komisija sudaroma sveikatos apsaugos ministro įsakymu. Komisiją sudaro 9 asmenys, iš jų bent 4 asmenys turi būti praktikuojantys universiteto ligoninės asmens sveikato […]
4. Priimdama sprendimą kompensuoti gydymo išlaidas konkrečiam pacientui ar teikti labai retai būklei gydyti skirtą vaistinį preparatą, medicinos pagalbos priemonę ir (ar) […]
5. Sveikatos apsaugos ministro nustatyta tvarka Komisija priima sprendimus:
1) teikti arba neteikti sveikatos apsaugos ministrui labai retai būklei gydyti skirtą vaistinį preparatą, medicinos pagalbos priemonę ir (ar) asmens sveikatos priežiūros  […]
2) visiškai arba iš dalies (nustatydama kompensuojamą išlaidų dalį) kompensuoti vaistinio preparato, medicinos pagalbos priemonės įsigijimo ir (ar) asmens sveikatos priež […]
6. Prašymą dėl konkrečios labai retos būklės gydymo įtraukimo į teisės aktais numatytus išlaidų kompensavimo sąrašus ir (ar) apmokėjimo tvarkos aprašus pateikia universit […]
7. Prašymą dėl konkretaus paciento labai retos būklės gydymo išlaidų kompensavimo Komisijai pateikia pacientą gydanti atitinkamos srities tretinės asmens sveikatos prieži […]
1) raštu pateikia argumentuotą sprendimą prašymą pateikusiai asmens sveikatos priežiūros įstaigai ir pacientui, kurio labai retos būklės gydymo išlaidas prašoma kompensuo […]
2) skelbia posėdžių protokolus, išskyrus konfidencialią informaciją, Sveikatos apsaugos ministerijos interneto svetainėje;
3) nurodo Valstybinei ligonių kasai prie Sveikatos apsaugos ministerijos (toliau – Valstybinė ligonių kasa) išduoti garantinį raštą visiškai ar iš dalies (nurodydama komp […]
8. Kai sveikatos apsaugos ministras Komisijos teikimu yra įtraukęs vaistinį preparatą ir (ar) medicinos pagalbos priemonę į išlaidų kompensavimo sąrašus ir (ar) yra nusta […]
>>> 9. Jeigu pareiškėjas nesutinka su Komisijos priimtu sprendimu, jis per 10 darbo dienų nuo sprendimo gavimo dienos turi teisę pateikti skundą sveikatos apsaugos ministro nustatyta tvarka. Skundams dėl Komisijos priimtų sprendimų nagrinėti sveikatos apsaugos ministras sudaro nuolatinę Apeliacinę komisiją ir paskiria šios komisijos pirmininką. Apeliacinės komisijos funkcijas, jos sudarymo ir darbo organizavimo tvarką nustato sveikatos apsaugos ministras. Apeliacinė komisija, sveikatos apsaugos ministro nustatyta tvarka išnagrinėjusi pareiškėjo skundą, ne vėliau kaip per 20 darbo dienų priima vieną iš šių sprendimų:
>>> 1) patenkinti skundą ir pavesti Komisijai pakartotinai svarstyti prašymą, įvertinant Apeliacinės komisijos nurodytus trūkumus;
2) atmesti skundą.
>>> 10. Apeliacinės komisijos sprendimai ir Komisijos sprendimai, priimti įvertinus Apeliacinės komisijos sprendimą pagal šio straipsnio 9 dalies 1 punktą, pareiškėjo arba paciento gali būti skundžiami Regionų administraciniam teismui. Apeliacinės komisijos sprendimų ir Komisijos sprendimų, priimtų įvertinus Apeliacinės komisijos sprendimą pagal šio straipsnio 9 dalies 1 punktą, apskundimui ir nagrinėjimui mutatis mutandis taikomos Lietuvos Respublikos administracinių bylų teisenos įstatymo nuostatos dėl išankstinio ginčų nagrinėjimo ne teismo tvarka institucijų priimtų sprendimų apskundimo ir nagrinėjimo.
11. Šiame straipsnyje nurodytų vaistinių preparatų, medicinos pagalbos priemonių ir (ar) asmens sveikatos priežiūros paslaugų įsigijimo išlaidos kompensuojamos iš Privalo […]
12. Šis straipsnis neapima sprendimų dėl vaistinių preparatų, medicinos pagalbos priemonių ir (ar) asmens sveikatos priežiūros paslaugų išlaidų kompensavimo iš Privalomoj […]
TRYLIKTASIS SKIRSNIS
Skirsnis neteko galios nuo 2009-07-01:
Nauja skirsnio redakcija:
KETURIOLIKTASIS SKIRSNIS
VALSTYBINĖ VEIKLOS SU FARMACIJOS PRODUKTAIS PRIEŽIŪRA

### 5addd9fe62f1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### 5fed69221008
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### 11c86ddfc06d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

---

## Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputato statuso
Citing article, whole:
20 straipsnis. Deputato pažymėjimas ir deputato ženklas
¶1 Deputatas turi deputato pažymėjimą ir deputato ženklą, kurie jam įteikiami po to, kaip Taryba pripažino deputato įgaliojimus. Deputato pažymėjimu ir deputato ženklu deputatas naudojasi savo įgaliojimų laikotarpiu.
>>> ¶2 Deputato pažymėjimo ir ženklo pavyzdžius tvirtina Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas.
¶3 LIETUVOS RESPUBLIKOS
¶4 AUKŠČIAUSIOSIOS TARYBOS
¶5 PIRMININKAS V. LANDSBERGIS
¶6 Vilnius, 1990 m. balandžio 11 d.
¶7 Nr. I-137
¶8 Pakeitimai:
1.
¶9 LIETUVOS RESPUBLIKOS AUKŠČIAUSIOJI TARYBA, Įstatymas
¶10 Dėl Lietuvos Respublikos įstatymo "Dėl Aukščiausiosios Tarybos deputato statuso" papildymo
2.
¶11 LIETUVOS RESPUBLIKOS AUKŠČIAUSIOJI TARYBA, Įstatymas
¶12 Dėl Lietuvos Respublikos įstatymo "Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputato statuso" 4 straipsnio pakeitimo

### e7f59e67e92a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputato statuso

---

## Lietuvos Respublikos finansų įstaigų įstatymas
Citing article, whole:
15 straipsnis. Finansų įstaigos dalyvių sąrašas
1. Finansų įstaigos administracija privalo sudaryti ir tvarkyti finansų įstaigos dalyvių sąrašą. Sąraše turi būti ši informacija:
1) finansų įstaigos dalyvio: fizinio asmens – pavardė, vardas, gyvenamosios vietos adresas, pilietybė, asmens kodas ir (arba) asmens tapatybę patvirtinančio dokumento pavadinimas ir numeris; juridinio asmens – pavadinimas, įmonės registracijos kodas, buveinės vieta, administracijos vadovo pavardė, vardas;
2 ) jeigu finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalį valdo ne vienas asmuo – duomenys, nurodyti šio straipsnio 1 dalies 1 punkte, apie kiekvieną iš dalyvių ir jiems atstovaujantį asmenį;
3) dalyvio valdomų finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalių – akcijų arba pajų – skaičius, akcijų nominali vertė arba pajų dydis, kiti galimi identifikavimo duomenys (akcijų rūšis, klasė, emisijos numeris, jos registracijos numeris) bei suteikiamos turtinės ir neturtinės teisės;
4) įstatinio kapitalo ir (arba) balsavimo teisių dalių įsigijimo data;
5) duomenų apie įstatinio kapitalo ir (arba) balsavimo teisių dalių įsigijimą įtraukimo į finansų įstaigos dalyvių sąrašą data;
6) duomenys apie priežiūros institucijos sprendimą leisti įsigyti ir valdyti kvalifikuotąją finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalį, padidinti ją arba sumažinti, jeigu tai nustatyta Lietuvos Respublikos įstatymuose.
2. Finansų įstaigų dalyvių sąrašo duomenys turi būti atnaujinami ne rečiau kaip kartą per mėnesį. Be to, turi būti paskirtas asmuo, kuris nuolat žymėtų įvykusius pasikeitimus, teiktų informaciją apie sąraše esančius su finansų įstaigų dalyviais susijusius duomenis tiems asmenims, kuriems įstatymų nustatyta tvarka arba finansų įstaigos valdymo organų sprendimu yra suteikta tokia teisė, ir registruotų kiekvieną tokios informacijos pateikimo atvejį.
3. Duomenys, reikalingi atskleisti netiesioginį 5 procentų ar didesnio finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių valdymą, privalo būti įtraukiami į finansų įstaigos dalyvių sąrašą. Asmenys, valdantys arba įsigyjantys 5 procentus ar daugiau finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių, privalo pranešti finansų įstaigos administracijai apie jų netiesiogiai valdomą finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalį ir duomenis, reikalingus tam atskleisti.
PENKTASIS SKIRSNIS
FINANSŲ ĮSTAIGOS ORGANAI

### fb0f5dbf5d81
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos finansų įstaigų įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
28 straipsnis. Privalomojo sveikatos draudimo taryba
>>> 1. Privalomojo sveikatos draudimo taryba yra trišalio atstovavimo pagrindu sudaryta kolegiali patariamoji institucija. Privalomojo sveikatos draudimo tarybą sudaro, jos sudėtį ir Privalomojo sveikatos draudimo tarybos nuostatus (toliau – Tarybos nuostatai) tvirtina sveikatos apsaugos ministras.
2. Privalomojo sveikatos draudimo taryba atlieka šias funkcijas:
1) svarsto perspektyvinius ir einamuosius privalomojo sveikatos draudimo uždavinius;
2) teikia siūlymus sveikatos apsaugos ministrui dėl asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, sąrašo;
3) teikia išvadą dėl Privalomojo sveikatos draudimo fondo biudžeto projekto, Privalomojo sveikatos draudimo fondo metinių ataskaitų rinkinio;
4) teikia siūlymus sveikatos apsaugos ministrui dėl privalomąjį sveikatos draudimą reglamentuojančių teisės aktų;
5) teikia siūlymus sveikatos apsaugos ministrui dėl Valstybinės ligonių kasos ir asmens sveikatos priežiūros įstaigų sutarčių, Valstybinės ligonių kasos ir vaistinių ar V […]
6) nagrinėja Valstybinės ligonių kasos finansinę ir ekonominę veiklą;
7) nagrinėja kitus privalomojo sveikatos draudimo klausimus.
3. Privalomojo sveikatos draudimo tarybą sudaro 15 narių. Privalomojo sveikatos draudimo taryba sudaroma taip, kad būtų vienodai ir lygiateisiškai atstovaujama valstybės  […]
1) penki valstybės institucijų atstovai – po vieną Sveikatos apsaugos ministerijos, Socialinės apsaugos ir darbo ministerijos, Finansų ministerijos, Vyriausybės kanceliar […]
2) penki draudėjų (darbdavių) atstovai, iš kurių:
a) du darbdavių organizacijų atstovai, kurie deleguojami bendru Lietuvos pramonininkų konfederacijos, Lietuvos darbdavių konfederacijos, Lietuvos verslo konfederacijos, L […]
Papunkčio pakeitimai:
b) vienas Lietuvos savivaldybių asociacijos deleguotas atstovas;
c) vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas, kuris deleguojamas bendru Lietuvos gydytojų vadovų sąjungos, Lietuvos ligoninių asociacijos, Lietuvos […]
Papunkčio pakeitimai:
d) vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas, kuris deleguojamas bendru Lietuvos gydytojų sąjungos, Jaunųjų gydytojų asociacijos, Lietuvos slaugos sp […]
3) penki apdraustųjų atstovai, iš kurių:
a) vienas pacientų interesus ginančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
b) vienas sveiką gyvenseną propaguojančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
c) vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas, deleguojamas bendru Vyresnio amžiaus žmonių reikalų tarybos ir Asmens su  […]
Papunkčio pakeitimai:
d) vienas Lietuvos jaunimo organizacijų tarybos deleguotas atstovas;
e) vienas Lietuvos profesinių sąjungų konfederacijos deleguotas atstovas.
4. Likus ne mažiau kaip 40 dienų iki Privalomojo sveikatos draudimo tarybos kadencijos pabaigos, sveikatos apsaugos ministras kreipiasi į šio straipsnio 3 dalies 1, 2 pun […]
5. Privalomojo sveikatos draudimo taryba sudaroma dvejų metų kadencijai. Privalomojo sveikatos draudimo tarybos nariu asmuo gali būti ne ilgiau kaip dvi kadencijas iš eil […]
6. Privalomojo sveikatos draudimo tarybos darbui vadovauja pirmininkas. Sveikatos apsaugos ministrui patvirtinus Privalomojo sveikatos draudimo tarybos sudėtį, ne vėliau  […]
7. Privalomojo sveikatos draudimo tarybos nariu gali būti tvirtinamas tik nepriekaištingos reputacijos, turintis aukštąjį universitetinį arba jam prilygintą išsilavinimą  […]
8. Privalomojo sveikatos draudimo tarybos nariais negali būti:
1) įstaigų, įmonių ir organizacijų, kurios verčiasi farmacine veikla, išskyrus asmens sveikatos priežiūros įstaigas, kuriose veikia ligoninės vaistinės, ortopedijos įmoni […]
2) asmenys, pagal pareigas susiję tarpusavyje tiesioginio pavaldumo santykiais.
9. Privalomojo sveikatos draudimo taryba gali turėti visuomeninių patarėjų. Jų skaičius, funkcijos, kompetencija ir skyrimo (atrankos) tvarka nustatyta Tarybos nuostatuos […]
>>> 10. Privalomojo sveikatos draudimo tarybos nariai ir visuomeniniai patarėjai privalo deklaruoti privačius interesus Lietuvos Respublikos viešųjų ir privačių interesų derinimo valstybinėje tarnyboje įstatymo ir kitų teisės aktų nustatyta tvarka.
>>> 11. Privalomojo sveikatos draudimo tarybos posėdžiai yra teisėti, jeigu juose dalyvauja ne mažiau kaip 1/2 Privalomojo sveikatos draudimo tarybos narių. Privalomojo sveikatos draudimo tarybos sprendimai priimami posėdyje dalyvaujančių Privalomojo sveikatos draudimo tarybos narių balsų dauguma. Kai balsai pasiskirsto po lygiai, Privalomojo sveikatos draudimo tarybos pirmininko balsas yra lemiamas.
>>> 12. Privalomojo sveikatos draudimo tarybos nario įgaliojimai nutrūksta, kai:
>>> 1) pasibaigia Privalomojo sveikatos draudimo tarybos kadencijos laikas ir sveikatos apsaugos ministras patvirtina naują Privalomojo sveikatos draudimo tarybos sudėtį;
2) jis miršta;
>>> 3) jis atsistatydina ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos;
>>> 4) jį atšaukia deleguojanti institucija ar organizacija ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos;
5) teismas pripažįsta jį neveiksniu;
>>> 6) jis neatitinka šio straipsnio 7, 8 ir 10 dalyse nustatytų reikalavimų ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos.
13. Privalomojo sveikatos draudimo tarybos nario įgaliojimams nutrūkus šio straipsnio 12 dalies 2–6 punktuose nurodytais pagrindais, likusiam Privalomojo sveikatos draudi […]
14. Tarybos nuostatuose nustatyta tvarka Privalomojo sveikatos draudimo tarybos nario įgaliojimai stabdomi, jeigu jam įstatymų nustatyta tvarka yra pradėtas ikiteisminis  […]

### 48b80f66d425
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 1c05fc3481b0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 12cd606360d7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 6b9ac75936ea
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 531429f35ede
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### ab45f5c25e90
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 66bb36fe2852
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 7738d848c5d9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS
Citing article, whole:
7 straipsnis. 21 straipsnio pakeitimas
1. Pakeisti 21 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Kario tarnybos dienos ir suminė savaitės tarnybos trukmė nėra apribota ir priklauso nuo tarnybos poreikių. Detalius tarnybos dienos reikalavimus, kariui suteikiamą paros ir savaitės poilsį, užtikrinantį jo sveikatos bei darbingumo atgavimą, nustato statutai ir kiti krašto apsaugos sistemą reglamentuojantys teisės aktai. Kai dėl priežasčių, susijusių su profesinės karo tarnybos užduočių atlikimo specifika, krašto apsaugos ministro nustatytais atvejais nustatytas poilsis negali būti suteiktas, profesinės karo tarnybos kariui, užtikrinant minimalų poilsio laiką, už nesuteiktas poilsio dienas išmokama kompensacija, kuri apskaičiuojama proporcingai kariui nustatyto to mėnesio, kurį priimtas sprendimas mokėti kompensaciją, tarnybinio atlyginimo dydžiui, mėnesio darbo dienų skaičiui ir nesuteiktų poilsio dienų skaičiui.“
2. Pakeisti 21 straipsnio 10 dalį ir ją išdėstyti taip:
>>> „10. Lietuvos Respublikos piliečiui, profesinėje karo tarnyboje ir (ar) savanoriškoje nenuolatinėje karo tarnyboje ištarnavusiam ne mažiau kaip 20 metų arba nepertraukiamai ne mažiau kaip 30 dienų dalyvavusiam tarptautinėse operacijose ar specialiosiose misijose, arba garbingai atliekant tarnybą paleistam iš karo tarnybos dėl sveikatos sutrikimo, kuris atsirado dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar dėl priežasčių, susijusių su kario statusu, arba SSRS karinės agresijos laikotarpiu, 1991 m. sausio 11 d. – rugpjūčio 21 d., tarnaujant krašto apsaugos sistemoje gynusiam Lietuvos laisvę ir nepriklausomybę ir tarnavusiam iki 1993 m. rugpjūčio 31 d., iki Rusijos kariuomenės išvedimo iš Lietuvos Respublikos teritorijos, suteikiamas Lietuvos kariuomenės veterano vardas.“

### x6ae71b28509
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1993-08-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS
